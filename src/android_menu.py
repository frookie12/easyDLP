import subprocess
import sys
import threading
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk
from urllib.parse import urlparse


DOWNLOAD_FOLDER = Path("/storage/emulated/0/Download")


def is_valid_url(url):
    parsed_url = urlparse(url)
    return parsed_url.scheme in {"http", "https"} and bool(parsed_url.netloc)


def find_ytdlp():
    try:
        import yt_dlp  # noqa: F401
        return [sys.executable, "-m", "yt_dlp"]
    except ImportError:
        return None


def run_ytdlp(choice, url, append_output, finish):
    ytdlp = find_ytdlp()
    if ytdlp is None:
        append_output(
            "Could not find yt-dlp.\n"
            "Install it in Pydroid 3 with: pip install -U yt-dlp\n"
        )
        finish(False)
        return

    if not is_valid_url(url):
        append_output("Please enter a valid HTTP or HTTPS URL.\n")
        finish(False)
        return

    try:
        DOWNLOAD_FOLDER.mkdir(parents=True, exist_ok=True)
    except OSError as error:
        append_output(f"Could not create the download folder:\n{error}\n")
        finish(False)
        return

    arguments = ytdlp + ["-P", str(DOWNLOAD_FOLDER)]

    if choice == 1:
        arguments += [
            "-f",
            "bv*+ba/b",
            "--merge-output-format",
            "mp4",
            url,
        ]
    elif choice == 2:
        arguments += [
            "-x",
            "--audio-format",
            "mp3",
            url,
        ]
    else:
        append_output("Unknown download option.\n")
        finish(False)
        return

    try:
        process = subprocess.Popen(
            arguments,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
        )

        assert process.stdout is not None
        for line in process.stdout:
            append_output(line)

        return_code = process.wait()
        if return_code == 0:
            append_output(f"\nDownload finished.\nThe file should be in:\n{DOWNLOAD_FOLDER}\n")
            finish(True)
        else:
            append_output(f"\nyt-dlp failed with exit code {return_code}.\n")
            finish(False)
    except FileNotFoundError:
        append_output("Android could not start yt-dlp.\n")
        finish(False)
    except subprocess.CalledProcessError as error:
        append_output(f"yt-dlp failed with exit code {error.returncode}.\n")
        finish(False)
    except OSError as error:
        append_output(f"Could not start yt-dlp:\n{error}\n")
        finish(False)


class EasyDLPAndroid:
    def __init__(self, root):
        self.root = root
        self.downloading = False

        root.title("easyDLP")
        root.geometry("420x560")
        root.minsize(320, 440)

        style = ttk.Style(root)
        style.configure("Title.TLabel", font=("sans-serif", 18, "bold"))

        main = ttk.Frame(root, padding=16)
        main.pack(fill="both", expand=True)

        ttk.Label(main, text="easyDLP", style="Title.TLabel").pack(pady=(0, 16))
        ttk.Label(main, text="Video or playlist URL").pack(anchor="w")

        self.url_entry = ttk.Entry(main)
        self.url_entry.pack(fill="x", pady=(4, 12))

        buttons = ttk.Frame(main)
        buttons.pack(fill="x")

        self.video_button = ttk.Button(
            buttons,
            text="Download video",
            command=lambda: self.start_download(1),
        )
        self.video_button.pack(side="left", fill="x", expand=True, padx=(0, 6))

        self.audio_button = ttk.Button(
            buttons,
            text="Download MP3",
            command=lambda: self.start_download(2),
        )
        self.audio_button.pack(side="left", fill="x", expand=True)

        ttk.Label(main, text="Progress").pack(anchor="w", pady=(16, 4))

        output_frame = ttk.Frame(main)
        output_frame.pack(fill="both", expand=True)

        self.output = tk.Text(
            output_frame,
            height=12,
            wrap="word",
            state="disabled",
            font=("monospace", 10),
        )
        scrollbar = ttk.Scrollbar(output_frame, orient="vertical", command=self.output.yview)
        self.output.configure(yscrollcommand=scrollbar.set)
        self.output.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        ttk.Label(main, text=f"Saving to: {DOWNLOAD_FOLDER}").pack(anchor="w", pady=(8, 0))

    def append_output(self, text):
        self.root.after(0, self._append_output, text)

    def _append_output(self, text):
        self.output.configure(state="normal")
        self.output.insert("end", text)
        self.output.see("end")
        self.output.configure(state="disabled")

    def set_downloading(self, downloading):
        self.downloading = downloading
        state = "disabled" if downloading else "normal"
        self.video_button.configure(state=state)
        self.audio_button.configure(state=state)
        self.url_entry.configure(state=state)

    def finish(self, success):
        self.root.after(0, self.set_downloading, False)

    def start_download(self, choice):
        if self.downloading:
            return

        url = self.url_entry.get().strip()
        if not is_valid_url(url):
            messagebox.showerror("Invalid URL", "Enter a valid HTTP or HTTPS URL.")
            return

        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.configure(state="disabled")
        self.set_downloading(True)

        thread = threading.Thread(
            target=run_ytdlp,
            args=(choice, url, self.append_output, self.finish),
            daemon=True,
        )
        thread.start()


def main():
    root = tk.Tk()
    EasyDLPAndroid(root)
    root.mainloop()


if __name__ == "__main__":
    main()

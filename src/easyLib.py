from pathlib import Path
import shutil
import subprocess
import sys
from urllib.parse import urlparse

import tkinter as tk
from tkinter import filedialog


def choose_output_folder():

    try:
        root = tk.Tk()
        root.withdraw()     # hide empty Tkinter window

        folder = ""

        defaultFolder = Path.home() / "Downloads" / "easyDLP_downloads"
        defaultFolder.mkdir(parents=True, exist_ok=True)

        while True:
            yesNo = str(input(f"Use the default download folder in {defaultFolder}? (y/n): "))
            match yesNo:
                case 'y' | 'Y':
                    return defaultFolder

                case 'n' | 'N':
                    selected = filedialog.askdirectory(
                        title="Choose download folder",
                        initialdir=str(defaultFolder),
                        mustexist=True,
                        parent=root
                    )
                    break

                case _:
                    print("Invalid input. Please try again.")
                    continue

        if (selected):
            return Path(selected)

        print(f"No folder selected; using default: {defaultFolder}")
        return defaultFolder

        #return Path(selected) if folder else None     # None means the user cancels

    finally:
        root.destroy()



def is_valid_url(url):
    parsed_url = urlparse(url)
    return parsed_url.scheme in {"http", "https"} and bool(parsed_url.netloc)


def find_ytdlp():
    if getattr(sys, "frozen", False):
        app_dir = Path(sys.executable).resolve().parent
    else:
        app_dir = Path(__file__).resolve().parent.parent

    local_copy = app_dir / "yt-dlp.exe"
    if local_copy.is_file():
        return local_copy

    path_copy = shutil.which("yt-dlp.exe")
    if path_copy:
        return Path(path_copy).resolve()

    return None


def select_format(choice):
    video_format = ["3gp", "aac", "flv", "m4a", "mp3", "mp4", "ogg", "wav", "webm"]
    audio_format = ["aac", "alac", "flac", "m4a", "mp3", "opus", "vorbis", "wav"]

    select = ""

    while True:

        if choice == 1:
            for i in range(0, len(video_format)):
                if i == 4 or i == 7:
                    print(f"{i + 1}. {video_format[i]} (UNSUPPORTED TBD)")      # TODO: figure out yt-dlp keyword for mp3 and wav
                    continue

                print(f"{i + 1}. {video_format[i]}")

            try:
                select = int(input("Select your format (e.g. 1); Enter 0 to cancel: "))

                if select == 0:
                    return None

                if (select - 1 == 4 or select - 1 == 7 ):
                    print(f"'{video_format[select-1]}' is not supported yet.\n")
                    continue

                if (select < 0 or select > len(video_format)):
                    print("Invalid choice. Please try again.\n")
                    continue

                return video_format[select - 1]

            except ValueError:
                print("Please enter a number.")
                continue


        elif choice == 2:
            for i in range(0, len(audio_format)):
                print(f"{i + 1}. {audio_format[i]}")

            try:
                select = int(input("Select your format (e.g. 1); Enter 0 to cancel: "))

                if select == 0:
                    return None

                if (select < 0 or select > len(audio_format)):
                    print("Invalid choice. Please try again.\n")
                    continue

                return audio_format[select - 1]

            except ValueError:
                print("Please enter a number.\n")
                continue

       # else:
       #     pass    # should be error here or something idk yet


def run_ytdlp(choice, url):
    ytdlp = find_ytdlp()
    if ytdlp is None:
        print("Could not find yt-dlp.exe.")
        print("Place it beside easyDLP.exe or add its folder to Windows PATH.")
        return False

    if not is_valid_url(url):
        print("Please enter a valid HTTP or HTTPS URL.")
        return False

    try:
        output_folder = choose_output_folder()

        if (output_folder is None):
            raise Exception("The selected folder does not exist.")
            return false

    except OSError as error:
        print(f"Could not create the download folder:\n{error}")
        return False

    format = select_format(choice)
    if format is None:
        return False

    if choice == 1 and format is not None:
        arguments = [
            str(ytdlp),
            "-P", str(output_folder),       # -P : Set the output directory
            "-f", "bv*+ba/b",
            "--merge-output-format", format,
            url,
        ]
    elif choice == 2 and format is not None:
        arguments = [
            str(ytdlp),
            "-P", str(output_folder),
            "-x",
            "--audio-format", format,
            url,
        ]
    else:
        print("Unknown download option")
        return False

    try:
        subprocess.run(arguments, check=True)
    except FileNotFoundError:
        print("Windows could not start yt-dlp.exe.")
        return False
    except subprocess.CalledProcessError as error:
        print(f"yt-dlp failed with exit code {error.returncode}.")
        return False
    except OSError as error:
        print(f"Could not start yt-dlp:\n{error}")
        return False

    print(f"Download finished. The file should be in:\n{output_folder}")
    return True
from pathlib import Path
import shutil
import subprocess
import sys
from urllib.parse import urlparse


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


def run_ytdlp(choice, url):
    ytdlp = find_ytdlp()
    if ytdlp is None:
        print("Could not find yt-dlp.exe.")
        print("Place it beside easyDLP.exe or add its folder to Windows PATH.")
        return False

    if not is_valid_url(url):
        print("Please enter a valid HTTP or HTTPS URL.")
        return False

    output_folder = Path.home() / "Downloads"
    try:
        output_folder.mkdir(parents=True, exist_ok=True)
    except OSError as error:
        print(f"Could not create the download folder:\n{error}")
        return False

    if choice == 1:
        arguments = [
            str(ytdlp),
            "-P", str(output_folder),       # -P : Set the output directory
            "-f", "bv*+ba/b",
            "--merge-output-format", "mp4",
            url,
        ]
    elif choice == 2:
        arguments = [
            str(ytdlp),
            "-P", str(output_folder),
            "-x",
            "--audio-format", "mp3",
            url,
        ]
    else:
        print("Unknown download option.")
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


def main():
    while True:
        print("==========  easyDLP  ==========")
        print("1. Download video")
        print("2. Download audio")
        print("3. Exit")

        try:
            choice = int(input("Enter your choice (1-3): "))
        except ValueError:
            print("Please enter a number.")
            continue

        if choice == 3:
            break

        if choice < 1 or choice > 3:
            print("Invalid choice. Please try again.")
            continue

        url = input("Enter the URL (including HTTPS path): ")

        run_ytdlp(choice, url)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting easyDLP.")

# TODO:
# - allow selection for audio format (mp3, wav, flac, etc.)
# - allow specifying output folder and filename
# - add options for other social media (Instagram, Twitter)
#   -> ESPECIALLY for Twitter:
#   -> make sure to download only the content on the tweet, do not download the content
#      inside the reply/thread

# NB: When done, try learning how to implement this in Android

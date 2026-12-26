from pathlib import Path
import shutil
import subprocess
import sys
import json
from urllib.parse import urlparse

import tkinter as tk
from tkinter import filedialog

video_format = ["3gp", "aac", "flv", "m4a", "mp3", "mp4", "ogg", "wav", "webm"]
audio_format = ["aac", "alac", "flac", "m4a", "mp3", "opus", "vorbis", "wav"]

def sort_default_folder():
    defaultFolder = defaultFolder = Path.home() / "Downloads" / "easyDLP_downloads"
    videoFolder = defaultFolder / "video"
    audioFolder = defaultFolder / "audio"

    for file in defaultFolder.iterdir():    # iterdir() checks files directly inside the default folder
        if not file.is_file():
            continue

        extension = file.suffix.lstrip(".").lower()

        if extension in video_format:
            destination = videoFolder / file.name
        elif extension in audio_format:
            destination = audioFolder / file.name
        """ 
        elif extension == "webm":
            while True:
                whichFolder = int(input(f"Put {str(file.name)} in which folder?: "))

                print("==========")
                print("1. Video")
                print("2. Audio")
                print("3. Skip")
                print("==========")

                match whichFolder:
                    case 1:
                        destination = videoFolder / file.name
                        break
                    case 2:
                        destination = audioFolder / file.name
                        break
                    case 3:
                        print("Skipping the file...\n")
                        break

                    case _:
                        print("Invalid input. Please try again.")
                        continue
        else:
            continue        # skip the file if "not supported"
        """
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(file), str(destination))
        print(f"Moving {file.name} -> {destination.parent.name}/")


def choose_output_folder(choice):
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
                    if (choice == 1):
                        defaultFolder = Path.home() / "Downloads" / "easyDLP_downloads" / "video"
                        defaultFolder.mkdir(parents=True, exist_ok=True)
                        return defaultFolder

                    elif (choice == 2):
                        defaultFolder = Path.home() / "Downloads" / "easyDLP_downloads" / "audio"
                        defaultFolder.mkdir(parents=True, exist_ok=True)
                        return defaultFolder

                    else:
                        return None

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
    select = ""
    while True:
        if choice == 1:
            for i in range(0, len(video_format)):
                if i == 4 or i == 7:
                    print(f"{i + 1}. {video_format[i]} (UNSUPPORTED TBD)")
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

def get_warnings(choice, format, url, ytdlp = find_ytdlp()):
    metadata_args = [str(ytdlp), "--dump-single-json", "--no-warnings"]

    if choice == 1:
        metadata_args += ["-f", "bv*+ba/b", "--merge-output-format", format]

    elif choice == 2:
        metadata_args += ["-x", "--audio-format", format]

    metadata_args.append(url)

    result = subprocess.run(
        metadata_args,
        capture_output=True,
        text=True,
        check=True,
    )
    info = json.loads(result.stdout)

    selected_formats = info.get("requested_formats") or [info]

    height = max(
        (item.get("height") or 0 for item in selected_formats),
        default=0
    )

    sizes = [
        item.get("filesize") or item.get("filesize_approx")
        for item in selected_formats
    ]

    estimated_size = (
        sum(sizes)
        if sizes and all(size is not None for size in sizes)
        else None
    )

    warnings = []

    if height > 1000:
        warnings.append(f"Selected video quality is {height}p (above 1080p).")

    if estimated_size is not None and estimated_size > 100 * 1024 * 1024:
        size_mib = estimated_size / (1024 * 1024)
        warnings.append(f"Estimated size is {size_mib:.0f} MiB (over 100 MiB).")

    if warnings:
        print("\n".join(warnings))
        while True:
            answer = str(input("Continue anyway? (y/n): ").strip().lower())
            if answer == "y":
                # print("Download cancelled")
                return True
            elif answer == "n":
                return False
            else:
                print("Invalid choice. Try again.")
                continue

    return True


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
        output_folder = choose_output_folder(choice)

        if (output_folder is None):
            raise Exception("The selected folder does not exist.")
            return false

        format = select_format(choice)
        if format is None:
            return False

        arguments = []
        isContentOkay = get_warnings(choice, format, url, ytdlp)

        if (isContentOkay):
            if choice == 1 and format is not None:
                arguments = [
                    str(ytdlp),
                    "-P", str(output_folder),  # -P : Set the output directory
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
        elif not isContentOkay:
            print("Download cancelled\n")
            return False
        else:
            print("Unknown download option\n")
            return False

        subprocess.run(arguments, check=True)

    except OSError as error:
        print(f"Could not create the download folder:\n{error}\n")
        return False
    except FileNotFoundError:
        print("Windows could not start yt-dlp.exe.")
        return False
    except subprocess.CalledProcessError as error:
        print(f"yt-dlp failed with exit code {error.returncode}.\n")
        return False
    except OSError as error:
        print(f"Could not start yt-dlp:\n{error}\n")
        return False

    print(f"Download finished. The file should be in:\n{output_folder}\n")
    return True
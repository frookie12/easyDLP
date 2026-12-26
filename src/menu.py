import easyLib as el
from pathlib import Path
import os
import subprocess

def main():
    while True:
        print("==========  easyDLP  ==========")
        print("1. Download video")
        print("2. Download audio")
        print("3. Show easyDLP default directory")
        print("4. Update yt-dlp")
        print("5. Sort files in default directory")
        print("6. Exit")

        try:
            choice = int(input("Enter your choice (1-6): "))
        except ValueError:
            print("Please enter a number.\n")
            continue

        if choice == 1 or choice == 2:
            url = input("Enter the URL (including HTTPS path): ")
            el.run_ytdlp(choice, url)
            continue

        if choice == 3:
            defaultFolder = Path.home() / "Downloads" / "easyDLP_downloads"
            defaultFolder.mkdir(parents=True, exist_ok=True)

            os.startfile(str(defaultFolder))
            print("Window called\n")
            continue

        if choice == 4:
            ytdlp = el.find_ytdlp()
            args = [ytdlp, "-U"]

            subprocess.run(args, check=True)
            continue

        if choice == 5:
            el.sort_default_folder()

        if choice == 6:
            break

        if choice < 1 or choice > 5:
            print("Invalid choice. Please try again.\n")
            continue


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting easyDLP.")
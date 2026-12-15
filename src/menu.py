import easyLib as el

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

        el.run_ytdlp(choice, url)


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

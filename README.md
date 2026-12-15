# easyDLP
Basically GUI wrapper for yt-dlp (https://github.com/yt-dlp/yt-dlp) because sometimes I'm too lazy to type long ahh command in cmd

1. Have yt-dlp installed first (link above), since this wrapper only runs pre-defined commands for yt-dlp
so if you don't have it installed, this wrapper won't work.

2. Put yt-dlp.exe in the same folder as this wrapper, or add it to your PATH variable.

3. To create an executable, open PowerShell or some shit in your project folder and then:
```
python -m PyInstaller --onefile --name easyDLP src\menu.py         # for terminal version


LOLOLOLOLOLOLOLOLOLOLOLOLOLOLOLOLOLOLOLOLOLOLOLOLOLOL       # for GUI version
```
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

As of now, I'm still working on the CLI version of this wrapper as a personal practice. You could say that this is basically a scripting project?
To be honest, I'm not even sure anymore, but this is still a fun project to work on.

The original idea was conceived by me, but the initial version was created using Github Copilot (vibe coded?). Naturally, I realize that since this project is something to make my life easier—
and I also wanna do a project for once—I decided to manually write every single idea of my own or suggested ones by Copilot into this project.

This UI wrapper will not work without the yt-dlp project and its contributors. Shoutout to every FOSS project and contributor out there!
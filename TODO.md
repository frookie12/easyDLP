# TODO:
- [ ] show the necessary metadata of that link (e.g title, duration etc.)
      before letting the user change the filename/make it default
- [ ] move/sort the output file into subfolders (video/audio) in the default file even before and after using
- [ ] create a feature that "tracks" back the original content source:
   *  modify the metadata to include its content ID (works if the filename is by yt-dlp default)
   *  find out which website -> paste the content ID into suitable link -> call browser

## Optional TODO:
- [x] write a script to ask whether yt-dlp should be updated
- [ ] write error handlers
- [ ] event handlers:
  * keyboard interruption
  * mouse wheel for selection

### Nota Bene: 
> - When done, try learning how to implement this in **Android**
> - So far, the issue with downloading contents from a quoting tweet hasn't been fixed
>   by the chads in yt-dlp project, so might as well wait for now
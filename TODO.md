# TODO:
- [ ] implement app preference/do not ask again  (e.g. use default folder?)
    - maybe use TOML or JSON?
- [ ] show the necessary metadata of that link (e.g title, duration etc.)
      before letting the user change the filename/make it default
- [ ] create a feature that "tracks" back the original content source:
   *  modify the metadata to include its content ID (works if the filename is by yt-dlp default)
   *  find out which website -> paste the content ID into suitable link -> call browser

## Optional TODO:
- [ ] write error handlers
- [ ] event handlers:
  * keyboard interruption
  * mouse wheel for selection

### Nota Bene: 
> - When done, try learning how to implement this in **Android**, even though someone else already did
> - So far, the issue with downloading contents from a quoting tweet hasn't been fixed
>   by the chads in yt-dlp project, so might as well wait for now
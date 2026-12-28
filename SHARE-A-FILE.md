# Share one file with the bubble

Firefox in the bubble cannot see your files. This gives it one file, read-only.

## Add the file

1. Open the `firefox-bubble` script in a text editor and find this line near the
   top:

   ```
   # SHARED_FILE="$HOME/path/to/your/file.pdf"
   ```

2. Remove the `# ` at the start and set your path. Example:

   ```
   SHARED_FILE="$HOME/Documents/hello.html"
   ```

3. Save, close the bubble if it is open, then start it with the file:

   ```
   ./firefox-bubble file:///home/user/shared/hello.html
   ```

   If the bubble is already running with the file shared, enter this in the
   address bar instead:

   ```
   file:///home/user/shared/hello.html
   ```

   Change only `hello.html` to your file's name. Keep `/home/user/shared/` as it
   is: that is the folder's name inside the bubble, not your username.

## File types

Any type can be shared. HTML, PDF, images and text open in Firefox, and MP4 and
MP3 usually play. Word, Excel and ZIP files cannot be displayed, but you can
upload them to a website.

## Writing the path

- Use `$HOME`, not `~`.
- Keep the quotes, with no spaces around `=`.
- In the address, write spaces in the file name as `%20`: `my%20file.html`.

## Change or stop

- Different file: change the path and restart the bubble.
- Stop sharing: put `# ` back at the start of the line and restart.
- Edited the file itself: restart the bubble to see the new version.

## Good to know

- Only this one file is shared. Images, CSS or scripts stored next to an HTML
  page will not load.
- Do not share a file that contains passwords. A website that broke into Firefox
  could read it.
- The file must exist at the same path on every PC where you use this script,
  otherwise the bubble will not start.

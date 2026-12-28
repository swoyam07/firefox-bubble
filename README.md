# firefox-bubble

Firefox in a bubblewrap sandbox. It cannot see your files, plays sound, has no
microphone, includes uBlock Origin, Privacy Badger and DuckDuckGo, and forgets
everything when closed.

## Set up on another Arch PC

Step-by-step version with commands to copy: `SETUP.md`. In short:

1. `sudo pacman -S --needed firefox bubblewrap python pipewire-pulse`
2. Copy this whole folder over (any location is fine).
3. `chmod +x firefox-bubble`
4. `./firefox-bubble check` : every line except the last should say "(good)".
5. `./firefox-bubble`

Your settings come along: the first start loads them from `my-settings.tar.gz`.

## Git

`.gitignore` leaves out `template/` and old backups. Everything else is needed.
After changing settings, run `./firefox-bubble export` before you commit, or the
other PC gets the old ones. A PC that already has settings does not pick up new
ones by itself: after `git pull`, run `./firefox-bubble import my-settings.tar.gz`.

## Move only the settings

If the other PC already has this folder, send just one file:

1. Here: `./firefox-bubble export` writes `my-settings.tar.gz`.
2. There: `./firefox-bubble import my-settings.tar.gz`

Import replaces the settings there and keeps the previous ones in a
`template-old-...` folder. Run export again after each change in edit mode.
Only import files you made yourself. `MY-SETTINGS.md` is a readable list and is
not updated automatically.

Needs a Wayland session. It does not work on the linux-hardened kernel by default.
The sound lines of the check need `pactl` (package `libpulse`).

## Use

| Command | What it does |
|---|---|
| `./firefox-bubble` | Daily use. Starts from your saved settings, wiped on close |
| `./firefox-bubble edit` | Change settings, then close Firefox. They are saved |
| `./firefox-bubble export` | Puts your saved settings into one file |
| `./firefox-bubble import FILE` | Loads settings from that file |
| `./firefox-bubble check` | Tests the isolation |

Use edit mode only for settings and uBlock options, not for browsing. Cookies,
logins and history from edit mode are deleted when it closes; settings,
bookmarks and extensions are kept.

## Change settings (edit mode)

1. Close the bubble, then run `./firefox-bubble edit`.
2. Change what you want in Firefox, uBlock Origin or the other extensions.
3. Close the Firefox window and wait for the terminal prompt. It is now saved.
4. Run `./firefox-bubble export` to update `my-settings.tar.gz`.

Changes made without `edit` are wiped when Firefox closes.

## Share one file

Set the file's path in the `SHARED_FILE` line near the top of the `firefox-bubble` script, restart the
bubble, then enter this in the address bar (only the file name changes):

```
file:///home/user/shared/hello.html
```

Any file type can be shared. Full steps: `SHARE-A-FILE.md`.

## Reset

Close the bubble and delete the contents of `template/`. The next start loads
`my-settings.tar.gz` again. For a plain Firefox, move that file away too.

## Files

- `SETUP.md` : setting up a new PC, step by step
- `SHARE-A-FILE.md` : giving the bubble one file
- `firefox-bubble` : the script
- `audio-only-proxy.py` : lets playback through, refuses recording
- `*.xpi` : the three extensions, loaded read-only
- `my-settings.tar.gz` : your exported settings
- `MY-SETTINGS.md` : readable list of those settings
- `template/` : your saved settings, used at every start (the only place edit mode writes)

## Limits

The bubble shares your internet connection, home network, clipboard, graphics
card and Linux kernel. It is not anonymous, and it is not a virtual machine.
Downloads are lost on close.

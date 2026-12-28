# Set up on a new PC

The settings and extensions are already inside this folder. Copy the commands
below in order. Needs Arch Linux and a Wayland session.

## 1. Copy the folder

Put the whole `firefox-bubble` folder in `Downloads` on the new PC. With Git:

```
cd ~/Downloads
git clone YOUR-REPO-ADDRESS firefox-bubble
```

## 2. Check for Wayland

```
echo $XDG_SESSION_TYPE
```

It must print `wayland`. If it prints `x11`, log out and choose a Wayland session
on the login screen.

## 3. Install the programs

```
sudo pacman -S --needed firefox bubblewrap python pipewire-pulse libpulse
```

If pacman says `pipewire-pulse` conflicts with `pulseaudio`, answer no and stop:
continuing would replace that PC's sound system.

## 4. Go to the folder and allow the script to run

```
cd ~/Downloads/firefox-bubble
chmod +x firefox-bubble
```

## 5. Test it

```
./firefox-bubble check
```

Every line except the last should say `(good)`.

## 6. Start it

```
./firefox-bubble
```

The first start loads the saved settings by itself.

Keep the terminal open while browsing. Closing Firefox wipes the session,
including downloads.

## Every day after that

```
cd ~/Downloads/firefox-bubble
./firefox-bubble
```

## Optional: open one of your own files

1. In the `firefox-bubble` script, change the `SHARED_FILE` line near the top to your file's path and remove
   the `# ` at the start:

   ```
   SHARED_FILE="$HOME/Documents/hello.html"
   ```

2. Restart the bubble and enter this in the address bar:

   ```
   file:///home/user/shared/hello.html
   ```

Change only the file name at the end. `/home/user/shared/` stays the same on every
PC. More details: `SHARE-A-FILE.md`.

## If something goes wrong

| Message | What to do |
|---|---|
| `Permission denied` | Run `chmod +x firefox-bubble` again |
| `missing program: ...` | Repeat step 3 |
| `needs a Wayland session` | See step 2 |
| `no sound available` | Run `systemctl --user enable --now pipewire-pulse.socket`, then start again |
| `SHARED_FILE is not a file` | Fix the path, see `SHARE-A-FILE.md` |
| Warning about `D-Bus` or `machine-id` | Harmless, ignore it |

# Love Ice 2 — itch.io builds

Use the Ren'Py **8.5.3 SDK** and select this project in the launcher.

## Desktop download

1. Open **Build Distributions**.
2. Select **Build for itch.io (Windows, macOS, Linux)**. Deselect other packages if you only want the itch.io ZIP.
3. Click **Build**. The output is `love_ice_2-0.1-itch.zip` (the version comes from `config.version`).
4. Upload that ZIP to your itch.io game's edit page as a downloadable file and mark it for Windows, macOS, and Linux.

This package contains the game and the desktop runtimes. Players extract the ZIP and launch `love_ice_2.exe` on Windows, `love_ice_2.app` on macOS, or `love_ice_2.sh` on Linux. It does not run in a browser.

For command-line builds on macOS or Linux, replace `/path/to/renpy-sdk` with your SDK location and run from the project root:

```sh
/path/to/renpy-sdk/renpy.sh /path/to/renpy-sdk/launcher distribute "$PWD" --package itch --destination "$PWD/builds"
```

## Browser / HTML5

1. In the launcher, open **Web** (or **Web (Beta)**) and install web support if prompted.
2. Choose **Build Web Application**, then **Test in Browser**.
3. Upload the generated `*-web.zip` to itch.io, set the project kind to **HTML**, and select **This file will be played in the browser** for that upload.
4. Use a 4:3 embed area, such as 960 × 720, matching the game's 1448 × 1086 virtual resolution. Enable fullscreen if desired.

Use the web ZIP produced by Ren'Py, with `index.html` at its root. The desktop itch.io ZIP cannot be used as an HTML upload.

## Optional launcher upload

The upload destination in `game/options.rpy` is configured as `movep/love-ice-2`, corresponding to https://movep.itch.io/love-ice-2. Build the desktop package, then choose **Upload to itch.io** in the launcher and follow its authentication prompts using an account with access to this project. The custom `*-itch.zip` package maps to the `win-osx-linux` channel.

Building a ZIP does not upload or publish the game. Uploading is a separate launcher action.

## Before release

Run **Check Script (Lint)**, then test the main menu, name input, map destinations, save/load, and the sea ending. Test the downloaded package on each supported platform and test the web build in a browser before publishing it. The save directory remains `love_ice-1789810777`; existing saved player names are retained as entered.

References: [Ren'Py distributions](https://www.renpy.org/doc/html/build.html), [Ren'Py web builds](https://www.renpy.org/doc/html/web.html).

# Resolve Audio Fixer

Resolve Audio Fixer is a Linux desktop app that prepares video files for use in DaVinci Resolve by replacing their audio with 48 kHz, 24-bit PCM audio. It copies the video stream without re-encoding it.

The app scans the selected source folder and its subfolders for `.mp4`, `.mov`, `.mkv`, `.avi`, and `.mxf` files. For each file, it creates a corresponding `_resolve.mov` in the selected output folder, preserving the source folder structure. If a name already exists, a number is added to avoid overwriting it.

## Run the prebuilt AppImage

The AppImage is a separate, large download and is not stored in this repository. Download the English [v1.0.0 AppImage from Releases](https://github.com/jonashellsen/resolve-pcm-converter/releases/tag/v1.0.0).

1. In your file manager, open the folder containing the downloaded `.AppImage`.
2. Right-click the file, open **Properties**, and enable **Allow executing file as a program** (the wording may vary by Linux desktop).
3. Double-click the AppImage to start the app.

Alternatively, open a terminal in the download folder and run the following, replacing the example filename with the name of the downloaded file:

```bash
chmod +x Resolve-Audio-Fixer.AppImage
./Resolve-Audio-Fixer.AppImage
```

In the app, select a source folder and an output folder, then click **Start Processing**. When processing finishes, use **Open Results Folder** to view the converted files.

Release v1.0.0 was tested on CachyOS with KDE, including conversion and opening the results folder. Other Linux distributions have not been independently tested. If KDE's desktop integration does not launch the AppImage from a deeply nested path, move it to a short path such as `~/Resolve-Audio-Fixer.AppImage`.

## Run from source

The source version requires Linux, Python 3, the `customtkinter` Python package, and FFmpeg available on your `PATH`.

```bash
python3 -m pip install customtkinter
python3 gui.py
```

On some Linux distributions, Tkinter must also be installed from the system package manager (often the package is named `python3-tk`).

## FFmpeg in the v1.0.0 release

The v1.0.0 AppImage uses an Ubuntu 24.04 build of FFmpeg 7.0.2 with built-in codecs only, described as LGPL 2.1-or-later. It does not include the external x264, x265, xvidcore, Rubber Band, or vid.stab libraries used in an earlier test build. The release includes a [matching source-and-notice archive](https://github.com/jonashellsen/resolve-pcm-converter/releases/download/v1.0.0/UBUNTU24-FOLDER-ENV-FIX-COMPLETE-SOURCE-NOTICE-PACKAGE.tar.xz) containing source, notices, build details, and checksums.

The archive documents that it does not claim a bit-for-bit reproducible rebuild or provide formal legal clearance. This note describes the bundled FFmpeg build only and does not characterize the overall app's licensing.

## Files

- `gui.py` — desktop interface
- `core.py` — folder scanning and FFmpeg conversion
- `gui.spec` — PyInstaller build specification

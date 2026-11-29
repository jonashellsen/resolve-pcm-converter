# Resolve Audio Fixer

Resolve Audio Fixer is a Linux desktop app that prepares video files for use in DaVinci Resolve by replacing their audio with 48 kHz, 24-bit PCM audio. It copies the video stream without re-encoding it.

The app scans the selected source folder and its subfolders for `.mp4`, `.mov`, `.mkv`, `.avi`, and `.mxf` files. For each file, it creates a corresponding `_resolve.mov` in the selected output folder, preserving the source folder structure. If a name already exists, a number is added to avoid overwriting it.

## Run the prebuilt AppImage

The AppImage is a separate, large download and is not stored in this repository. When an English AppImage release is available, download it from this repository's **Releases** page.

1. In your file manager, open the folder containing the downloaded `.AppImage`.
2. Right-click the file, open **Properties**, and enable **Allow executing file as a program** (the wording may vary by Linux desktop).
3. Double-click the AppImage to start the app.

Alternatively, open a terminal in the download folder and run the following, replacing the example filename with the name of the downloaded file:

```bash
chmod +x ResolveAudioFixer.AppImage
./ResolveAudioFixer.AppImage
```

In the app, select a source folder and an output folder, then click **Start Processing**. When processing finishes, use **Open Results Folder** to view the converted files.

## Run from source

The source version requires Linux, Python 3, the `customtkinter` Python package, and FFmpeg available on your `PATH`.

```bash
python3 -m pip install customtkinter
python3 gui.py
```

On some Linux distributions, Tkinter must also be installed from the system package manager (often the package is named `python3-tk`).

## FFmpeg notice

The bundled FFmpeg binary's `-L` output identifies it as FFmpeg 7.0.2 static, built with `--enable-gpl --enable-version3`, and reports that it is licensed under the GNU GPL version 3 or later. See [FFmpeg's legal information](https://ffmpeg.org/legal.html) and the [GNU GPL version 3 license](https://www.gnu.org/licenses/gpl-3.0.html).

The exact corresponding FFmpeg source and build package have not been verified or included here. Those exact source/build details still need to accompany any public release of a binary containing this FFmpeg build. This notice applies only to the bundled FFmpeg binary and does not state that the overall app is license-cleared.

## Files

- `gui.py` — desktop interface
- `core.py` — folder scanning and FFmpeg conversion
- `gui.spec` — PyInstaller build specification

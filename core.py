import subprocess
import os
import sys
import shutil

def get_ffmpeg_path():
    appdir = os.environ.get("APPDIR")
    if appdir:
        appimage_ffmpeg = os.path.join(appdir, "usr", "bin", "ffmpeg")
        if os.path.isfile(appimage_ffmpeg) and os.access(appimage_ffmpeg, os.X_OK):
            return appimage_ffmpeg

    if getattr(sys, "frozen", False):
        executable_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
        nearby_ffmpeg = os.path.join(executable_dir, "ffmpeg")
        if os.path.isfile(nearby_ffmpeg) and os.access(nearby_ffmpeg, os.X_OK):
            return nearby_ffmpeg

    system_ffmpeg = shutil.which("ffmpeg")
    if system_ffmpeg:
        return system_ffmpeg

    return None

def get_unique_path(target_path):
    if not os.path.exists(target_path):
        return target_path
    base = os.path.splitext(target_path)[0]
    extension = os.path.splitext(target_path)[1]
    counter = 1
    while os.path.exists(f"{base}_{counter}{extension}"):
        counter += 1
    return f"{base}_{counter}{extension}"

def remux_for_resolve(input_path, target_file_path):
    if not os.path.exists(input_path):
        return False, f"File not found: {input_path}"

    os.makedirs(os.path.dirname(target_file_path), exist_ok=True)

    ffmpeg_path = get_ffmpeg_path()
    if not ffmpeg_path:
        return False, "FFmpeg not found. Bundle usr/bin/ffmpeg or install FFmpeg on PATH."

    command = [
        ffmpeg_path, '-i', input_path,
        '-c:v', 'copy', '-c:a', 'pcm_s24le', '-ar', '48000', '-y',
        target_file_path
    ]

    try:
        subprocess.run(command, capture_output=True, text=True, check=True)
        return True, target_file_path
    except subprocess.CalledProcessError as e:
        return False, f"FFmpeg error: {e.stderr}"
    except Exception as e:
        return False, f"Error: {str(e)}"

def process_directory(input_dir, output_dir, log_callback, progress_callback):
    """
    input_dir: Where the source files are located.
    output_dir: Where the processed files should be saved.
    log_callback: For text messages.
    progress_callback: For progress from 0.0 to 1.0.
    """
    video_extensions = ('.mp4', '.mov', '.mkv', '.avi', '.mxf')
    found_files = []

    # 1. Samla in filer rekursivt
    for root, dirs, files in os.walk(input_dir):
        # Avoid scanning the output folder if it is inside the input folder
        if os.path.abspath(root).startswith(os.path.abspath(output_dir)):
            continue

        for file in files:
            if file.lower().endswith(video_extensions):
                found_files.append(os.path.join(root, file))

    total_files = len(found_files)
    if total_files == 0:
        if log_callback: log_callback("⚠️ No video files found.")
        return False, None

    if log_callback:
        log_callback(f"📂 Found {total_files} files. Starting...")
        log_callback("-" * 30)

    success_count = 0
    error_count = 0

    for index, full_path in enumerate(found_files):
        # Calculate the relative path to preserve the folder structure
        rel_path = os.path.relpath(full_path, input_dir)
        filename_no_ext = os.path.splitext(os.path.basename(full_path))[0] + "_resolve.mov"

        # Keep the file in the corresponding subfolder in the output folder
        target_dir = os.path.join(output_dir, os.path.dirname(rel_path))
        target_file_path = os.path.join(target_dir, filename_no_ext)
        target_file_path = get_unique_path(target_file_path)

        success, message = remux_for_resolve(full_path, target_file_path)

        # Update the progress bar (0.0 to 1.0)
        if progress_callback:
            progress = (index + 1) / total_files
            progress_callback(progress)

        if success:
            if log_callback: log_callback(f"✅ [{os.path.basename(full_path)}] -> OK")
            success_count += 1
        else:
            if log_callback: log_callback(f"❌ [{os.path.basename(full_path)}] -> FAIL")
            error_count += 1

    final_msg = f"🏁 Done! Successful: {success_count}, Failed: {error_count}"
    if log_callback: log_callback("-" * 30)
    if log_callback: log_callback(final_msg)

    return True, output_dir

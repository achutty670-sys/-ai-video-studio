import os
import subprocess

def run_pipeline():
    # Transcribe input audio/video
    print("Transcribing...")
    subprocess.run(["whisper", "input.mp4", "--model", "base"])

    # Process video with FFmpeg
    print("Processing video...")
    subprocess.run(["ffmpeg", "-i", "input.mp4", "-vf", "scale=1280x720", "output.mp4"])

    # Generate thumbnail
    print("Generating thumbnail...")
    subprocess.run(["ffmpeg", "-y", "-ss", "00:00:01", "-i", "output.mp4", "-vframes", "1", "thumbnail.jpg"])

if __name__ == "__main__":
    run_pipeline()

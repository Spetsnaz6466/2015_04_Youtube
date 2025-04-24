"""
Download youtube audio on m4a audio.
Input: full web address // Output on the same directory
"""
# Use pytubefix instead of oytube
import os
os.system("pip install pytubefix")
from pytubefix import YouTube


def youtubeAudioVideoDownload(url):
    """
    This function downloads the audio from a youtube video
    """
    from pytubefix.cli import on_progress
    yt = YouTube(url, on_progress_callback=on_progress)
    print("\nDownloading ... ",yt.title)
    ys = yt.streams.get_audio_only()
    ys.download()
    os.system("explorer.exe .")
    print("\nFile downloaded!!")

def urlWebAddress()-> str:
    os.system("clear")
    os.system("ls -lsa")
    url = input("Input Video url: ")
    return url

if __name__ == "__main__":
    youtubeAudioVideoDownload( urlWebAddress() )
    os.system("echo Program executed...")

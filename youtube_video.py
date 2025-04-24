# Use pytubefix instead of oytube
import os
os.system("pip install pytubefix")
from pytubefix import YouTube


def youtubeVideoDownload(url):
    """
    This function downloads the video from youtube given a url web address
    """
    from pytubefix.cli import on_progress
    yt = YouTube(url, on_progress_callback=on_progress)
    print("\nDownloading ... ",yt.title)
    ys = yt.streams.get_highest_resolution()
    ys.download()
    os.system("explorer.exe .")
    print("\nFile downloaded!!")

def urlWebAddress()-> str:
    os.system("clear")
    os.system("ls -lsa")
    url = input("Input Video url: ")
    return url

if __name__ == "__main__":
    youtubeVideoDownload( urlWebAddress() )
    os.system("echo Program executed ...")

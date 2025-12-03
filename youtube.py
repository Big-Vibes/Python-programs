from pytube import YouTube
import tkinter as tk
from tkinter import  filedialog

def download_video(url, path):
    try:
        yt = YouTube(url)
        streams = yt.streams.filter(progressive = True, file_extension = "mp4")
        higest_stream = streams.get_highest_resolution()
        higest_stream.download(output_path=path)
        print(f"Video downloaded successfully to {path}")

    except Exception as e:
        print(f"An error occurred: {e}")

def open_file_dialog():
    folder = filedialog.askdirectory()
    if folder:
        print(f"Selected folder: {folder}")
    return folder

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw() # Hide the root window

    video_url = input("Enter YouTube video URL: ")
    save_dir = open_file_dialog()
    if save_dir:
        print ("Started downloading ....")
        download_video(video_url, save_dir)        
    else:
        print("please select a folder to save the videoA12.")
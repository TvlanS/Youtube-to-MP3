from utils.funct import Yt_download

downloader = Yt_download(
    url = "https://www.youtube.com/watch?v=OLQRAMZi--c",
    path = rf"C:\Users\tvlan\OneDrive\Documents\Python Files\45.0 Youtube MP3_WAV Downloader\data",
    )

downloader.download_video()
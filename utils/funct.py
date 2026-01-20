from pytubefix import YouTube
from pydub import AudioSegment
from pyprojroot import here
import re
import os

class Yt_download:
    def __init__(self, 
                 url: str,
                 path :str,
                 start : int  = None,
                 end : int = None,
                 Wav : bool = False) -> None:
        self.url = url
        self.path = path
        self.start = start
        self.end = end
        self.Wav = Wav
    
    def sanitize_title(self,title):
        return re.sub(r'[\\/*?:"<>|]', "", title)
    
    def snip(self,audio):
        if  isinstance(self.start, (int, float)) and isinstance(self.end, (int, float)):
            start_time = self.start*60
            end_time = self.end*60
            audio = audio[start_time*1000:end_time*1000]
            print ("trimmed")
            return audio
        else :
            return audio
    
    def create_folder(self,folder_path):
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
            print(f"Folder '{folder_path}' created successfully.")
        else:
            print(f"Folder '{folder_path}' already exists.")

    
    def download_video(self,type = "mp3"):
        try :
            yt=YouTube(self.url)
            print("Downloading....")
            if type == "mp3":
                video = yt.streams.filter(only_audio=True).first()
            else :
                video = yt.streams.get_highest_resolution()
            print('run1')

            titles = self.sanitize_title(yt.title)

            print('run2')
            print(titles)

            filename = titles +str(self.start) +"-"+str(self.end) + "."+str(type)
            download_file = video.download(output_path=self.path , filename=filename)
            foldername = titles +str(self.start) +"-"+str(self.end)
            
            if self.Wav == True:
                print('run3')
                audio = AudioSegment.from_file(download_file, format="mp4")
                audio = self.snip(audio)
                print('run4')
                output_path = self.path
                wav_file = os.path.join(output_path, titles + ".wav")
                print('run5')
                wa = audio.export(wav_file, format="wav")
                print('run6')
            else :
                out_file = download_file
            print("Download Completed")
        
        except Exception as e:
         print(f"Error: {e}")
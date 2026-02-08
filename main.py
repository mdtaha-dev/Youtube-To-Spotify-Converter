import yt_dlp
import re


def get_title(youtube_url):
    with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
        info = ydl.extract_info(youtube_url, download=False)
        return info['title']
    
def clean_title(title):
    title = re.sub(r'\(.*?\)', '', title)
    title = re.sub(r'\[.*?\]', '', title)
    title = re.sub(r'official|video|lyrics', '', title, flags=re.I)
    return title.strip()
    
url = input("Enter YouTube URL: ")
raw = get_title(url)
print(clean_title(raw))
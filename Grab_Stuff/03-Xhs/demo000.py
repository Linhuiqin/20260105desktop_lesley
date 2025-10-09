import requests
import re
import json
import subprocess
import os

url = "https://www.bilibili.com/video/bv1vq4y1z7op"
headers = {"referer": "https://www.bilibili.com", "user-agent": "mozilla/5.0(windowsnt10.0;win64;x64)applewebkit/537.36(khtml,likegecko)chrome/108.0.0.0safari/537.36"}
response = requests.get(url=url, headers=headers)
print(response.text)
title = re.findall('|)', response.text)[0]
title = re.sub(r"(\/:*?<>|)", "", title)
html_data = re.findall('', response.text)[0]
json_data = json.loads(html_data)
video_url = json_data["data"]["dash"]["video"][0]["baseurl"]
audio_url = json_data["data"]["dash"]["audio"][0]["baseurl"]
video_content = requests.get(url=video_url, headers=headers).content
audio_content = requests.get(url=audio_url, headers=headers).content
with open(title + ".mp4", mode="wb") as f:
    f.write(video_content)
with open(title + ".mp3", mode="wb") as f:
    f.write(audio_content)
cmd = f"ffmpeg -i {title}.mp4 -i {title}.mp3 -c:v copy -c:a aac -strict experimental {title}(最终版).mp4"
subprocess.run(cmd, shell=True)
os.remove(f'{title}.mp3')
os.remove(f'{title}.mp4')
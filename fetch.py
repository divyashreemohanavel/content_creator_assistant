import requests

API_KEY = "AIzaSyAzDcjApZS6ONu6rPkT4XAdHzhl7PFn5gw"   # 🔥 put your key here

def get_video_id(url):
    if "v=" in url:
        return url.split("v=")[1].split("&")[0]
    
    elif "youtu.be/" in url:
        return url.split("youtu.be/")[1].split("?")[0]
    
    return None


def fetch_comments(video_id):
    url = "https://www.googleapis.com/youtube/v3/commentThreads"

    params = {
        "part": "snippet",
        "videoId": video_id,
        "key": API_KEY,
        "maxResults": 50
    }

    response = requests.get(url, params=params)
    data = response.json()

    comments = []

    for item in data.get("items", []):
        comment = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
        comments.append(comment)

    return comments
def get_channel_id(channel_name):
    url = "https://www.googleapis.com/youtube/v3/search"

    params = {
        "part": "snippet",
        "q": channel_name,
        "type": "channel",
        "key": API_KEY,
        "maxResults": 1
    }

    response = requests.get(url, params=params)
    data = response.json()

    items = data.get("items", [])
    if not items:
        return None

    return items[0]["snippet"]["channelId"]

def get_channel_videos(channel_id):
    url = "https://www.googleapis.com/youtube/v3/search"

    params = {
        "part": "snippet",
        "channelId": channel_id,
        "type": "video",
        "order": "date",
        "maxResults": 5,
        "key": API_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    video_ids = []

    for item in data.get("items", []):
        video_id = item["id"]["videoId"]
        video_ids.append(video_id)

    return video_ids
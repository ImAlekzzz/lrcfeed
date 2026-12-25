from lrclib import LrclibClient
from mutagen import File

client = LrclibClient()


s = File("Song.mp3")
if s is not None:
    tags = s.tags or {}
    title = tags.get("title") or tags.get("TIT2")
    artist = tags.get("artist") or tags.get("TPE1")
    duration = s.info.length if s.info else None


l = client.get(title, artist, duration = duration)
print(l.synced_lyrics)

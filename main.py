from lrclib import LrclibClient



client = LrclibClient()

s = client.get("Never Gonna Give You Up", "Rick Astley", duration = 213)
print(s.synced_lyrics)

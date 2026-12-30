#!/usr/bin/env python3
import re
import sys
from pathlib import Path
import argparse

from lrclib import LrclibClient
from mutagen import File
from mutagen.id3 import ID3, SYLT, USLT, Encoding
from mutagen.mp4 import MP4

EXTS = {".flac", ".m4a", ".ogg", ".opus", ".mp3", ".wav"}
LINE = re.compile(r"\[(\d+):(\d+(?:\.\d+)?)\]\s*(.*)")

def first_tag(tags, *keys):
    for key in keys:
        if key in tags:
            value = tags[key]
            value = getattr(value, "text", value)  # ID3 frame (WAV)
            return str(value[0])
    return None

def embed(path, lrc):
    audio = File(path)
    if isinstance(audio, MP4):
        audio["\xa9lyr"] = [lrc]
    elif path.suffix.lower() in {".mp3", ".wav"}:
        if audio.tags is None:
            audio.add_tags()
        synced = [(text, round((int(m) * 60 + float(s)) * 1000))
                  for m, s, text in LINE.findall(lrc)]
        plain = "\n".join(text for text, _ in synced)
        audio.tags.setall("SYLT", [SYLT(encoding=Encoding.UTF8, lang="eng",
                                        format=2, type=1, text=synced)])
        audio.tags.setall("USLT", [USLT(encoding=Encoding.UTF8, lang="eng",
                                        text=plain)])
    else:  # FLAC, OGG, Opus
        audio["LYRICS"] = lrc
    audio.save()

def add_lyrics(client, path):
    info = File(path, easy=True)
    if info is None:
        print(f"skip (unreadable): {path.name}")
        return
    tags = info.tags or {}
    title = first_tag(tags, "title", "TIT2")
    artist = first_tag(tags, "artist", "TPE1")
    if not title or not artist:
        print(f"skip (no title/artist): {path.name}")
        return
    song = client.get(title, artist, duration=round(info.info.length))
    if song is None or not song.synced_lyrics:
        print(f"no synced lyrics: {path.name}")
        return
    embed(path, song.synced_lyrics)
    print(f"added: {path.name}")

def main():
    parser = argparse.ArgumentParser(
        prog="lrcfeed",
        description="Fetch synced lyrics from LRCLIB and embed them in music files.",
        epilog="Example: lrcfeed ~/Music/album song.flac",
    )
    parser.add_argument(
        "targets", nargs="*", type=Path,
        default=[Path.home() / "Music"],
        help="files or folders to process (default: ~/Music)",
    )
    targets = parser.parse_args().targets

    client = LrclibClient()
    for target in targets:
        files = target.rglob("*") if target.is_dir() else [target]
        for path in files:
            if path.suffix.lower() not in EXTS:
                continue
            try:
                add_lyrics(client, path)
            except Exception as e:  # one bad song shouldn't stop the run
                print(f"failed: {path.name}: {e}")

if __name__ == "__main__":
    main()

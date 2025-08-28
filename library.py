import random
import json
import os

SONGS_FILE = "data/songs.json"

def load_songs():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(SONGS_FILE):
        return []
    try:
        with open(SONGS_FILE, "r") as f:
            data = f.read().strip()
            if not data:   # if file is empty
                return []
            return json.loads(data)
    except json.JSONDecodeError:
        return []   # fallback if corrupted

def save_songs(songs):
    os.makedirs("data", exist_ok=True)
    with open(SONGS_FILE, "w") as f:
        json.dump(songs, f, indent=4)

def display_songs():
    songs = load_songs()  # load fresh
    if not songs:
        print("No songs in library yet.")
        return
    print("\n--- Song Library ---")
    for idx, s in enumerate(songs, start=1):
        print(f"{idx}. {s['title']} - {s['artist']} ({s.get('duration', '?')} min)")

def filter_by_artist(artist):
    songs = load_songs()
    found = [s for s in songs if s['artist'].lower() == artist.lower()]
    if not found:
        print(f"No songs found by {artist}")
    else:
        print(f"\nSongs by {artist}:")
        for s in found:
            print("-", s['title'])

def recursive_shuffle(song_list=None, shuffled=None):
    if song_list is None:
        song_list = load_songs()
    if shuffled is None:
        shuffled = []
    if not song_list:
        return shuffled
    idx = random.randint(0, len(song_list)-1)
    shuffled.append(song_list[idx])
    return recursive_shuffle(song_list[:idx] + song_list[idx+1:], shuffled)

def add_song():
    while True:
        songs = load_songs()
        title = input("Enter song title: ").strip()
        artist = input("Enter artist: ").strip()
        duration = float(input("Enter duration (min): ").strip())
        file_path = input("Enter audio file path (e.g., music_files/song.mp3): ").strip()
        if not os.path.exists(file_path):
            print("⚠️ File does not exist! Please check the path.")
            continue
        songs.append({"title": title, "artist": artist, "duration": duration, "file": file_path})
        save_songs(songs)
        print(f"Added '{title}' by {artist} to library.\n")

        more = input("Do you want to add another song? (yes/no): ").strip().lower()
        if more != "yes":
            print("Returning to main menu...")
            break
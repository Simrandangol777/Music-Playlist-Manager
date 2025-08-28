import os
import json
from collections import deque
from library import load_songs
import pygame

pygame.mixer.init()  # initialize mixer once at start

play_queue = deque()
party_votes = {}
HISTORY_FILE = "data/history.json"
history_stack = []

# load/save history functions remain same
def load_history():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(HISTORY_FILE):
        return []
    try:
        with open(HISTORY_FILE, "r") as f:
            data = f.read().strip()
            if not data:
                return []
            return json.loads(data)
    except json.JSONDecodeError:
        return []

def save_history(history_stack):
    os.makedirs("data", exist_ok=True)
    with open(HISTORY_FILE, "w") as f:
        json.dump(history_stack, f, indent=4)

history_stack = load_history()

current_song = None  # track currently playing song

def play_song(title):
    global current_song
    songs = load_songs()
    for s in songs:
        if s['title'].lower() == title.lower():
            current_song = s
            history_stack.append(s)
            save_history(history_stack)
            pygame.mixer.music.load(s['file'])
            pygame.mixer.music.play()  # non-blocking
            print(f"Now Playing 🎵 {s['title']} - {s['artist']}")
            return
    print("Song not found.")

def stop_song():
    pygame.mixer.music.stop()
    print("Playback stopped.")

def pause_song():
    pygame.mixer.music.pause()
    print("Playback paused.")

def resume_song():
    pygame.mixer.music.unpause()
    print("Playback resumed.")

def play_next_song(title):
    songs = load_songs()
    for s in songs:
        if s['title'].lower() == title.lower():
            play_queue.appendleft(s)
            print(f"Queued {s['title']} to play next.")
            return
    print("Song not found.")

def party_mode(title):
    songs = load_songs()
    for s in songs:
        if s['title'].lower() == title.lower():
            party_votes[s['title']] = party_votes.get(s['title'], 0) + 1
            print(f"Upvoted {s['title']} (votes: {party_votes[s['title']]})")
            return
    print("Song not found.")

def show_history():
    if not history_stack:
        print("No songs played yet.")
    else:
        print("\n--- Listening History ---")
        for s in history_stack:
            print("-", s['title'], "by", s['artist'])

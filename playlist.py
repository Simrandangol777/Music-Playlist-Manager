import json, os

PLAYLIST_FILE = "data/playlists.json"

def load_playlists():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(PLAYLIST_FILE):
        return {}
    try:
        with open(PLAYLIST_FILE, "r") as f:
            data = f.read().strip()
            if not data:
                return {}
            return json.loads(data)
    except json.JSONDecodeError:
        return {}

def save_playlists(playlists):
    os.makedirs("data", exist_ok=True)
    with open(PLAYLIST_FILE, "w") as f:
        json.dump(playlists, f, indent=4)

playlists = load_playlists()

def create_playlist():
    from library import load_songs # import inside function to avoid circular import
    songs= load_songs()

    name = input("Enter playlist name: ")
    if name in playlists:
        print("Playlist already exists.")
    else:
        playlists[name] = []
        save_playlists(playlists)
        print(f"Playlist '{name}' created!")

    add_to_playlist(name)  # allow adding songs immediately

def add_to_playlist(name=None):
    from library import load_songs  # import inside function
    songs= load_songs()

    if not songs:
        print("No songs available in library!")
        return

    if not name:
        name = input("Enter playlist name: ")
        if name not in playlists:
            print("Playlist does not exist.")
            return
    while True:
        print("\nSelect songs to add (enter numbers separated by commas):")
        for idx, s in enumerate(songs, start=1):
            print(f"{idx}. {s['title']} - {s['artist']}")

        choices = input("Your choice: ").split(",")
        for c in choices:
            try:
                idx = int(c.strip()) - 1
                if 0 <= idx < len(songs):
                    playlists[name].append(songs[idx])
            except:
                continue

        save_playlists(playlists)
        print("Songs added to playlist!")

        more = input("Do you want to add more songs to this playlist? (yes/no): ").strip().lower()
        if more != "yes":
            break

def view_playlists():
    if not playlists:
        print("No playlists yet.")
        return
    print("\n--- Playlists ---")
    for name, songs_list in playlists.items():
        print(f"\n{name}:")
        for s in songs_list:
            print("-", s['title'])

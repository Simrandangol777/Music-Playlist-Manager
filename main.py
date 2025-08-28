from library import display_songs, filter_by_artist, recursive_shuffle, add_song
from playlist import create_playlist, view_playlists, add_to_playlist
from controls import play_song, stop_song, pause_song, resume_song, play_next_song, party_mode, show_history

def main():
    while True:
        print("\n=== Music Playlist Manager ===")
        print("1. View Song Library")
        print("2. Filter Songs by Artist")
        print("3. Shuffle Songs (Recursive)")
        print("4. Add Song to Library")
        print("5. Create Playlist")
        print("6. View Playlists")
        print("7. Add Song(s) to Playlist")
        print("8. Play a Song")
        print("9. Play Next (Queue)")
        print("10. Party Mode (Priority Queue)")
        print("11. Show Listening History")
        print("12. Stop Current Song")
        print("13. Pause Current Song")
        print("14. Resume Current Song")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            display_songs()
        elif choice == "2":
            artist = input("Enter artist name: ")
            filter_by_artist(artist)
        elif choice == "3":
            from library import recursive_shuffle, load_songs
            song_list= load_songs()
            shuffled = recursive_shuffle(song_list)
            print("\nShuffled Songs:")
            for s in shuffled:
                print("-", s['title'])
        elif choice == "4":
            add_song()
        elif choice == "5":
            create_playlist()
        elif choice == "6":
            view_playlists()
        elif choice == "7":
            add_to_playlist()
        elif choice == "8":
            title = input("Enter song title to play: ")
            play_song(title)
        elif choice == "9":
            title = input("Enter song title to queue next: ")
            play_next_song(title)
        elif choice == "10":
            title = input("Enter song title to upvote for party mode: ")
            party_mode(title)
        elif choice == "11":
            show_history()
        elif choice == "12":
            stop_song()
        elif choice == "13":
            pause_song()
        elif choice == "14":
            resume_song()
        elif choice == "0":
            print("Goodbye")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()

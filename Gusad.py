# Emman Gusad
from Tapao import Playlist
from Martinez import Song

playlist = Playlist()

while True:
    action = input("\nChoose action (add, get, get all, remove, count, exit): ").strip().lower()

    if action == "add":
        title = input("Enter title: ").strip()
        artist = input("Enter artist: ").strip()
        album = input("Enter album: ").strip()
        duration = input("Enter duration: ").strip()
        language = input("Enter language: ").strip()
        song = Song(title, artist, album, duration, language)
        playlist.add(song)
        print("Song added.")
    elif action == "get":
        title = input("Enter title to search: ").strip()
        song = playlist.getByTitle(title)
        if song:
            print(f"Title: {song.title}")
            print(f"Artist: {song.artist}")
            print(f"Album: {song.album}")
            print(f"Duration: {song.duration}")
            print(f"Language: {song.language}")
        else:
            print("Song not found.")
    elif action == "get all":
        songs = playlist.getAll()
        if not songs:
            print("Playlist is empty.")
        else:
            for song in songs:
                print(song)
    elif action == "remove":
        title = input("Enter title to remove: ").strip()
        if playlist.removeByTitle(title):
            print("Song removed.")
        else:
            print("Song not found.")
    elif action == "count":
        print(f"Total songs: {playlist.count()}")
    elif action == "exit":
        break
    else:
        print("Invalid choice.")

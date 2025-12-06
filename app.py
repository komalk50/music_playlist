class SongNode:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist
        self.next = None  # Pointer to the next song in the playlist

class MusicPlaylist:
    def __init__(self):
        self.head = None  # The first song in the playlist

    def add_song(self, title, artist):
        new_song = SongNode(title, artist)
        if not self.head:
            self.head = new_song
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_song
        print(f"Added '{title}' by {artist} to the playlist.")

    def display_playlist(self):
        if not self.head:
            print("Playlist is empty.")
            return

        current = self.head
        print("\n--- Current Playlist ---")
        while current:
            print(f"Title: {current.title}, Artist: {current.artist}")
            current = current.next
        print("------------------------")

    def remove_song(self, title):
        if not self.head:
            print("Playlist is empty, cannot remove song.")
            return

        # If the song to remove is the head
        if self.head.title == title:
            self.head = self.head.next
            print(f"Removed '{title}' from the playlist.")
            return

        current = self.head
        prev = None
        while current and current.title != title:
            prev = current
            current = current.next

        if current:
            prev.next = current.next
            print(f"Removed '{title}' from the playlist.")
        else:
            print(f"Song '{title}' not found in the playlist.")

def main():
    my_playlist = MusicPlaylist()

    while True:
        print("\nMusic Playlist Menu:")
        print("1. Add a song")
        print("2. Remove a song")
        print("3. Display playlist")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            title = input("Enter song title: ")
            artist = input("Enter artist name: ")
            my_playlist.add_song(title, artist)
        elif choice == '2':
            title = input("Enter the title of the song to remove: ")
            my_playlist.remove_song(title)
        elif choice == '3':
            my_playlist.display_playlist()
        elif choice == '4':
            print("Exiting playlist application.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
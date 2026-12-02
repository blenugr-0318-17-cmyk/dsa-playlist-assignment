class Song:
    def __init__(self, song_id, title, artist, album, duration):
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration


class SinglyNode:
    def __init__(self, song):
        self.song = song
        self.next = None


class DoublyNode:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None


class CircularNode:
    def __init__(self, song):
        self.song = song
        self.next = None

class SinglyLinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def _validate_song(self, song):
        if not isinstance(song, Song):
            raise TypeError("Expected a Song instance.")
        if not isinstance(song.duration, int) or isinstance(song.duration, bool) or song.duration <= 0:
            raise ValueError("Song duration must be a positive integer.")
        curr = self.head
        while curr is not None:
            if curr.song.song_id == song.song_id:
                raise ValueError(f"Duplicate song_id {song.song_id!r} rejected.")
            curr = curr.next

    def add_song(self, song):
        self.insert_song(self.size, song)

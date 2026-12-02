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

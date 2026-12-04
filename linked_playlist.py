class Song:
    def __init__(self, song_id, title, artist, album, duration):
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration

    def __str__(self):
        mins, secs = divmod(self.duration, 60)
        return f"{self.title} - {self.artist} ({self.album}) [{mins}:{secs:02d}]"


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
    def insert_song(self, position, song):
        if not isinstance(position, int) or isinstance(position, bool) or position < 0 or position > self.size:
            raise IndexError(f"Position {position} out of range [0, {self.size}].")
        self._validate_song(song)

        new_node = SinglyNode(song)

        if self.size == 0:
            self.head = self.tail = self.current = new_node
        elif position == 0:
            new_node.next = self.head
            self.head = new_node
        elif position == self.size:
            self.tail.next = new_node
            self.tail = new_node
        else:
            prev_node = self.head
            for _ in range(position - 1):
                prev_node = prev_node.next
            new_node.next = prev_node.next
            prev_node.next = new_node

        self.size += 1

  
        def remove_song(self, song_id):
        if self.head is None:
            print("Playlist is empty; cannot remove song.")
            return False

        prev_node = self.tail
        curr = self.head
        found = False

        while True:
            if curr.song.song_id == song_id:
                found = True
                break
            prev_node = curr
            curr = curr.next
            if curr is self.head:
                break

        if not found:
            print(f"Song ID {song_id!r} not found.")
            return False

        successor = curr.next

        if self.size == 1:
            self.head = self.tail = self.current = None
        else:
            if curr is self.head:
                self.head = successor
                self.tail.next = self.head
            elif curr is self.tail:
                prev_node.next = self.head
                self.tail = prev_node
            else:
                prev_node.next = successor

            if curr is self.current:
                self.current = successor

        curr.next = None
        self.size -= 1
        return True
    def search_song(self, title):
        matches = []
        target = title.lower()
        curr = self.head
        while curr is not None:
            if curr.song.title.lower() == target:
                matches.append(curr.song)
            curr = curr.next
        return matches

    def current_song(self):
        return self.current.song if self.current is not None else None
    def next_song(self):
        if self.current is None:
            print("Playlist is empty.")
            return None
        if self.current.next is None:
            print("Already at the end of the playlist.")
            return self.current.song
        self.current = self.current.next
        return self.current.song

    def display_playlist(self):
        if self.head is None:
            print("[Empty Singly Playlist]")
            return
        curr = self.head
        index = 0
        while curr is not None:
            marker = " <-- CURRENT" if curr is self.current else ""
            print(f"{index}. {curr.song}{marker}")
            curr = curr.next
            index += 1
    def total_duration(self):
        total = 0
        curr = self.head
        while curr is not None:
            total += curr.song.duration
            curr = curr.next
        return total

    def reverse_playlist(self):
        if self.size <= 1:
            return
        old_head = self.head
        prev_node = None
        curr = self.head

        while curr is not None:
            nxt = curr.next
            curr.next = prev_node
            prev_node = curr
            curr = nxt

        self.head = prev_node
        self.tail = old_head
class DoublyLinkedPlaylist:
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

    def insert_song(self, position, song):
        if not isinstance(position, int) or isinstance(position, bool) or position < 0 or position > self.size:
            raise IndexError(f"Position {position} out of range [0, {self.size}].")
        self._validate_song(song)

        new_node = DoublyNode(song)

        if self.size == 0:
            self.head = self.tail = self.current = new_node
        elif position == 0:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        elif position == self.size:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        else:
            target = self.head
            for _ in range(position):
                target = target.next
            prev_node = target.prev
            new_node.prev = prev_node
            new_node.next = target
            prev_node.next = new_node
            target.prev = new_node

        self.size += 1
    def remove_song(self, song_id):
        if self.head is None:
            print("Playlist is empty; cannot remove song.")
            return False

        curr = self.head
        while curr is not None and curr.song.song_id != song_id:
            curr = curr.next

        if curr is None:
            print(f"Song ID {song_id!r} not found.")
            return False

        successor = curr.next
        predecessor = curr.prev

        if curr is self.head and curr is self.tail:
            self.head = self.tail = None
        elif curr is self.head:
            self.head = successor
            self.head.prev = None
        elif curr is self.tail:
            self.tail = predecessor
            self.tail.next = None
        else:
            predecessor.next = successor
            successor.prev = predecessor

        if curr is self.current:
            if self.head is None:
                self.current = None
            elif successor is not None:
                self.current = successor
            else:
                self.current = predecessor

        curr.next = None
        curr.prev = None
        self.size -= 1
        return True

    def search_song(self, title):
        matches = []
        target = title.lower()
        curr = self.head
        while curr is not None:
            if curr.song.title.lower() == target:
                matches.append(curr.song)
            curr = curr.next
        return matches
    def current_song(self):
        return self.current.song if self.current is not None else None

    def next_song(self):
        if self.current is None:
            print("Playlist is empty.")
            return None
        if self.current.next is None:
            print("Already at the end of the playlist.")
            return self.current.song
        self.current = self.current.next
        return self.current.song

    def previous_song(self):
        if self.current is None:
            print("Playlist is empty.")
            return None
        if self.current.prev is None:
            print("Already at the start of the playlist.")
            return self.current.song
        self.current = self.current.prev
        return self.current.song
    def display_playlist(self):
        if self.head is None:
            print("[Empty Doubly Playlist]")
            return
        curr = self.head
        index = 0
        while curr is not None:
            marker = " <-- CURRENT" if curr is self.current else ""
            print(f"{index}. {curr.song}{marker}")
            curr = curr.next
            index += 1

    def total_duration(self):
        total = 0
        curr = self.head
        while curr is not None:
            total += curr.song.duration
            curr = curr.next
        return total

    def reverse_playlist(self):
        if self.size <= 1:
            return
        curr = self.head
        while curr is not None:
            curr.prev, curr.next = curr.next, curr.prev
            curr = curr.prev 

        self.head, self.tail = self.tail, self.head
class CircularSinglyLinkedPlaylist:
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
        if self.head is None:
            return
        curr = self.head
        while True:
            if curr.song.song_id == song.song_id:
                raise ValueError(f"Duplicate song_id {song.song_id!r} rejected.")
            curr = curr.next
            if curr is self.head:
                break
    def add_song(self, song):
        self.insert_song(self.size, song)

    def insert_song(self, position, song):
        if not isinstance(position, int) or isinstance(position, bool) or position < 0 or position > self.size:
            raise IndexError(f"Position {position} out of range [0, {self.size}].")
        self._validate_song(song)

        new_node = CircularNode(song)

        if self.size == 0:
            new_node.next = new_node
            self.head = self.tail = self.current = new_node
        elif position == 0:
            new_node.next = self.head
            self.head = new_node
            self.tail.next = self.head
        elif position == self.size:
            new_node.next = self.head
            self.tail.next = new_node
            self.tail = new_node
        else:
            prev_node = self.head
            for _ in range(position - 1):
                prev_node = prev_node.next
            new_node.next = prev_node.next
            prev_node.next = new_node

        self.size += 1
   def remove_song(self, song_id):
      if self.head is None:
          print("Playlist is empty; cannot remove song.")
          return False

        prev_node = self.tail
        curr = self.head
        found = False

        while True:
            if curr.song.song_id == song_id:
                found = True
                break
            prev_node = curr
            curr = curr.next
            if curr is self.head:
                break

        if not found:
            print(f"Song ID {song_id!r} not found.")
            return False

        successor = curr.next

        if self.size == 1:
            self.head = self.tail = self.current = None
        else:
            if curr is self.head:
                self.head = successor
                self.tail.next = self.head
            elif curr is self.tail:
                prev_node.next = self.head
                self.tail = prev_node
            else:
                prev_node.next = successor

            if curr is self.current:
                self.current = successor

        curr.next = None
        self.size -= 1
        return True

    def search_song(self, title):
        matches = []
        if self.head is None:
            return matches
        target = title.lower()
        curr = self.head
        while True:
            if curr.song.title.lower() == target:
                matches.append(curr.song)
            curr = curr.next
            if curr is self.head:
                break
        return matches

    def current_song(self):
        return self.current.song if self.current is not None else None
    def next_song(self):
        if self.current is None:
            print("Playlist is empty.")
            return None
        self.current = self.current.next
        return self.current.song

    def display_playlist(self):
        if self.head is None:
            print("[Empty Circular Playlist]")
            return
        curr = self.head
        index = 0
        while True:
            marker = " <-- CURRENT" if curr is self.current else ""
            print(f"{index}. {curr.song}{marker}")
            curr = curr.next
            index += 1
            if curr is self.head:
                break

    def total_duration(self):
        if self.head is None:
            return 0
        total = 0
        curr = self.head
        while True:
            total += curr.song.duration
            curr = curr.next
            if curr is self.head:
                break
        return total

    def reverse_playlist(self):
        if self.size <= 1:
            return
        old_head = self.head
        prev_node = self.tail
        curr = self.head

        while True:
            nxt = curr.next
            curr.next = prev_node
            prev_node = curr
            curr = nxt
            if curr is old_head:
                break

        self.head = prev_node
        self.tail = old_head
        self.tail.next = self.head

 

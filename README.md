# Linked List Playlist

A small Python project that builds a music playlist three different ways, using three kinds of linked lists. It's a good way to see how each one behaves in a real-world setting.

## What's inside

- `linked_playlist.py`: the main code, with the `Song` class and the three playlist types
- `test_playlist.py`: a demo and set of checks that prints PASS or FAIL for each one

## The three playlists

- **SinglyLinkedPlaylist:** Songs only move forward. When you reach the last song, it stays put.
- **DoublyLinkedPlaylist:** Songs move forward and backward, so it's the only one with `previous_song()`.
- **CircularSinglyLinkedPlaylist:** The last song connects back to the first, so pressing next on the final song wraps around to the start.

## What you can do with a playlist

All three work the same way unless noted.

- `add_song(song)`: adds a song to the end
- `insert_song(position, song)`: adds a song at a specific spot (0 is the front)
- `remove_song(song_id)`: removes a song by its ID. Returns `True` if removed, `False` if not found
- `search_song(title)`: finds songs by title (ignores upper/lowercase) and returns all matches
- `current_song()`: shows which song is selected right now
- `next_song()`: moves to the next song
- `previous_song()`: moves back one song (doubly linked only)
- `display_playlist()`: prints the whole playlist and marks the current song
- `total_duration()`: adds up the length of every song, in seconds
- `reverse_playlist()`: flips the order of the playlist

## Rules the playlists enforce

- Every song needs its own `song_id`. Duplicates are rejected.
- A song's duration must be a whole number of seconds greater than zero.
- A song position must be between 0 and the current size of the list.
- If you remove the song that's currently playing, the next song is selected. If it was the last one, the previous song is selected instead. A circular list wraps to the first song.

## How to run it

You need Python 3. No extra packages are required.

1. Put both files in the same folder.
2. Open a terminal in that folder.
3. Run:

```
python test_playlist.py
```

You'll see a list of `[PASS]` lines. If something breaks, you'll see `[FAIL]` with a short description of what went wrong.

## Quick example

```python
from linked_playlist import Song, DoublyLinkedPlaylist

playlist = DoublyLinkedPlaylist()
playlist.add_song(Song(1, "Hyperballad", "Björk", "Post", 321))
playlist.add_song(Song(2, "Army of Me", "Björk", "Post", 235))

playlist.display_playlist()
playlist.next_song()
print(playlist.current_song())
print(playlist.total_duration())  # 556
```

A `Song` takes an ID, title, artist, album, and duration in seconds.

from linked_playlist import (
    Song,
    SinglyLinkedPlaylist,
    DoublyLinkedPlaylist,
    CircularSinglyLinkedPlaylist,
)


def make_sample_songs():
    """Return three fresh songs whose durations total 620 seconds.

    A + C = 380 (used by the circular deletion check after removing B).
    """
    a = Song(1, "Cherry-coloured Funk", "Cocteau Twins", "Heaven or Las Vegas", 180)
    b = Song(2, "Hyperballad", "Björk", "Post", 240)
    c = Song(3, "Pearly Dewdrops' Drops", "Cocteau Twins", "The Moon and the Melodies", 200)
    return a, b, c


def check(condition, message):
    if condition:
        print(f"[PASS] {message}")
    else:
        print(f"[FAIL] {message}")


def run_section_7_demo():
    print("=== SECTION 7 DEMONSTRATION (CONDITIONALS) ===")

    # 1. Singly Linked List Demo
    s_list = SinglyLinkedPlaylist()
    a, b, c = make_sample_songs()
    s_list.add_song(a)
    s_list.add_song(b)
    s_list.add_song(c)

    if s_list.total_duration() == 620:
        print("[PASS] Singly total duration is 620 seconds.")
    else:
        print(f"[FAIL] Expected duration 620, got {s_list.total_duration()}.")

    if s_list.current_song() == a:
        print("[PASS] Initial current song is Cherry-coloured Funk.")
    else:
        print("[FAIL] Initial current song mismatch.")

    s_list.next_song()
    check(s_list.current_song() == b, "Singly next_song() moves to Hyperballad.")

    s_list.next_song()
    check(s_list.current_song() == c, "Singly next_song() moves to Pearly Dewdrops' Drops.")

    s_list.next_song()
    if s_list.current_song() == c:
        print("[PASS] Advancing past tail in Singly keeps Pearly Dewdrops' Drops selected.")
    else:
        print("[FAIL] Singly boundary changed current song unexpectedly.")

    # 2. Doubly Linked List Demo
    d_list = DoublyLinkedPlaylist()
    a, b, c = make_sample_songs()
    d_list.add_song(a)
    d_list.add_song(b)
    d_list.add_song(c)

    d_list.next_song()  # b
    d_list.next_song()  # c
    d_list.previous_song()  # back to b
    if d_list.current_song() == b:
        print("[PASS] Doubly previous_song() steps back to Hyperballad.")
    else:
        print("[FAIL] Doubly previous_song() failed.")

    # 3. Circular Linked List Demo & Deletion + Reversal
    c_list = CircularSinglyLinkedPlaylist()
    a, b, c = make_sample_songs()
    c_list.add_song(a)
    c_list.add_song(b)
    c_list.add_song(c)

    c_list.next_song()  # b
    c_list.next_song()  # c
    c_list.next_song()  # wraps to a
    check(c_list.current_song() == a, "Circular next_song() wraps from end to first song.")

    # Move to B, delete B -> becomes A, C with C selected, duration 380
    c_list.next_song()  # b
    removed = c_list.remove_song(2)
    if removed and c_list.current_song() == c and c_list.total_duration() == 380:
        print("[PASS] Removing B leaves C selected with 380s total duration.")
    else:
        print("[FAIL] Circular deletion state did not match expected values.")

    # Reverse remaining -> becomes C, A with C still selected
    c_list.reverse_playlist()
    if (
        c_list.head is not None
        and c_list.tail is not None
        and c_list.head.song == c
        and c_list.tail.song == a
        and c_list.tail.next is c_list.head
        and c_list.current_song() == c
    ):
        print("[PASS] Reversed circular list is C -> A (circular) with C still selected.")
    else:
        print("[FAIL] Circular reversal pointers or selection failed.")

    print()


def run_edge_case_tests():
    print("=== EDGE CASE CHECKS (CONDITIONALS) ===")
    for PlaylistClass in (
        SinglyLinkedPlaylist,
        DoublyLinkedPlaylist,
        CircularSinglyLinkedPlaylist,
    ):
        name = PlaylistClass.__name__
        pl = PlaylistClass()

        if pl.head is None and pl.tail is None and pl.current is None and pl.current_song() is None:
            print(f"[PASS] {name}: empty list initializes head, tail, and current to None.")
        else:
            print(f"[FAIL] {name}: empty list state is not all None.")

        s1 = Song("ID1", "Venus as a Boy", "Björk", "Debut", 100)
        s2 = Song("ID2", "VENUS AS A BOY", "Björk", "Debut (Live)", 150)
        s3 = Song("ID3", "Fifty-Fifty Clown", "Cocteau Twins", "Four-Calendar Café", 200)

        pl.insert_song(0, s1)
        pl.insert_song(1, s3)
        pl.insert_song(1, s2)  # Order: s1, s2, s3
        check(pl.current_song() == s1, f"{name}: first song stays selected after later insertions.")

        found = pl.search_song("venus as a boy")
        if len(found) == 2 and found[0] == s1 and found[1] == s2:
            print(f"[PASS] {name}: case-insensitive search returned both matching tracks.")
        else:
            print(f"[FAIL] {name}: search_song failed.")

        # Duplicate ID check
        try:
            pl.add_song(Song("ID1", "Army of Me", "Björk", "Post", 120))
            print(f"[FAIL] {name}: duplicate ID was not rejected.")
        except ValueError:
            print(f"[PASS] {name}: duplicate ID rejected with ValueError.")

        # Out-of-range position check
        try:
            pl.insert_song(5, Song("ID4", "Bluebeard", "Cocteau Twins", "Four-Calendar Café", 120))
            print(f"[FAIL] {name}: out-of-range position was not rejected.")
        except IndexError:
            print(f"[PASS] {name}: out-of-range position rejected with IndexError.")

        # Select tail (s3) and delete it
        pl.next_song()  # s2
        pl.next_song()  # s3
        pl.remove_song("ID3")
        if isinstance(pl, CircularSinglyLinkedPlaylist):
            check(pl.current_song() == s1, f"{name}: deleting tail selects circular successor (s1).")
        else:
            check(pl.current_song() == s2, f"{name}: deleting tail selects predecessor (s2).")

        # Clear remaining songs
        pl.remove_song("ID1")
        pl.remove_song("ID2")
        if pl.head is None and pl.tail is None and pl.current is None and pl.size == 0:
            print(f"[PASS] {name}: deleting all songs resets playlist cleanly.")
        else:
            print(f"[FAIL] {name}: playlist did not reset cleanly after removing all songs.")


if __name__ == "__main__":
    run_section_7_demo()
    run_edge_case_tests()

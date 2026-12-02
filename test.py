from linked_playlist import (
    Song,
    SinglyLinkedPlaylist,
    DoublyLinkedPlaylist,
    CircularSinglyLinkedPlaylist,
)
ssage}")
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

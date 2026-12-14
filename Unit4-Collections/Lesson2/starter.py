# Playlist Manager, Part 1: the menu and the list tools
# This is the first piece of the program you will grow all unit.
# 1. Run the file. The checks print first, then the menu starts.
# 2. Do STEP 1 to STEP 5, one function each. Run after each one: aim for PASS.
# 3. STEP 6: wire your functions into the menu. Stuck? Open the walkthrough deck.


def show_playlist(playlist):
    """Print the playlist numbered from 1. (Given.)"""
    if len(playlist) == 0:
        print("Your playlist is empty.")
        return
    for i in range(len(playlist)):
        print(f"{i + 1}. {playlist[i]}")


def add_songs(playlist, text):
    """text holds one or more titles split by commas, like "Hey, Wow".
    Add each title to the END of playlist with its spaces trimmed.
    Skip empty titles. Return how many songs you added."""
    # STEP 1: split(","), strip() each title, keep the ones
    # that are not "", then add them to playlist
    new_songs = []
    for title in text.split(","):
        title = title.strip()
        if title != "":
            new_songs.append(title)
    playlist.extend(new_songs)
    return len(new_songs)


def remove_song(playlist, title):
    """Remove the first copy of title.
    Return True if you removed it, False if it was not there. Never crash."""
    # STEP 2: check with in first, then remove()
    if title in playlist:
        playlist.remove(title)
        return True
    return False


def play_next(playlist):
    """Take the FIRST song off the playlist and return it.
    Return None if the playlist is empty."""
    # STEP 3: pop() can take a position. What happens on an empty list?
    if playlist:
        return playlist.pop(0)
    return None


def find_song(playlist, title):
    """Return a tuple (position, copies).
    position counts from 1; copies is how many times title appears.
    Missing title: return (None, 0)."""
    # STEP 4: in, index(), count(). Remember: index() counts from 0
    if title not in playlist:
        return (None, 0)
    return (playlist.index(title) + 1, playlist.count(title))


def a_to_z(playlist):
    """Return a NEW list in A to Z order. Do not change playlist."""
    # STEP 5: sorted() or .sort()? Only one leaves playlist alone
    return sorted(playlist)


def insert_song(playlist, position, title):
    """Done early. Put title at position (counting from 1).
    Allowed positions: 1 up to len(playlist) + 1. Return True if inserted, else False."""
    # STEP 7 (done early): check the position, then insert()
    pass


def main():
    playlist = ["Blinding Lights", "Levitating", "Golden Hour"]
    while True:
        print()
        print("=== Playlist Manager ===")
        print("1 Show   2 Add      3 Remove   4 Play next")
        print("5 Find   6 A to Z   7 Add at position   0 Quit")
        choice = input("Choose: ").strip()

        if choice == "1":
            show_playlist(playlist)
        elif choice == "2":
            text = input("Song title(s), comma-separated: ")
            added = add_songs(playlist, text)
            print(f"Added {added} song(s).")
        # STEP 6: add an elif for options 3, 4, 5 and 6.
        # Each one: ask for a title if it needs one, call your function,
        # then print a clear message. Option 5 gets back two values.
        # Done early: option 7 asks for a position. int() can crash on "abc".
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Please type a number from the menu.")


# ---------- Checks: don't change anything below this line ----------

def check(name, got, expected):
    if got == expected:
        print("PASS", name)
    else:
        print("FAIL", name, "| expected", expected, "| got", got)


def run_checks():
    songs = ["Hey"]
    check("add_songs count", add_songs(songs, " Wow , Ouch,  "), 2)
    check("add_songs list", songs, ["Hey", "Wow", "Ouch"])

    songs = ["Hey", "Wow", "Hey"]
    check("remove_song found", remove_song(songs, "Hey"), True)
    check("remove_song list", songs, ["Wow", "Hey"])
    check("remove_song missing", remove_song(songs, "Ouch"), False)

    songs = ["Hey", "Wow"]
    check("play_next song", play_next(songs), "Hey")
    check("play_next list", songs, ["Wow"])
    check("play_next empty", play_next([]), None)

    songs = ["Jazz", "Pop", "Jazz"]
    check("find_song found", find_song(songs, "Jazz"), (1, 2))
    check("find_song missing", find_song(songs, "Rock"), (None, 0))

    songs = ["Wow", "Ash", "Hey"]
    check("a_to_z order", a_to_z(songs), ["Ash", "Hey", "Wow"])
    check("a_to_z leaves list alone", songs, ["Wow", "Ash", "Hey"])

    songs = ["A", "C"]
    check("done early: insert middle", insert_song(songs, 2, "B"), True)
    check("done early: list", songs, ["A", "B", "C"])
    check("done early: bad position", insert_song(songs, 9, "Z"), False)


if __name__ == "__main__":
    run_checks()
    main()

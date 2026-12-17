# playlist_backups.py  (References and Copies)
# Write each function. Press Run. Every check prints PASS or FAIL.
# Steps 1 to 4 must all pass. Step 5 is a challenge.


def same_list(a, b):
    # STEP 1: return True if a and b are the SAME list, not just equal.
    pass


def safe_add(playlist, title):
    # STEP 2: return a NEW list with title at the end. Leave playlist alone.
    pass


def safe_remove(playlist, title):
    # STEP 3: return a NEW list without the first copy of title.
    # If title is missing, return a copy. Leave playlist alone.
    pass


def with_intro(playlist):
    # STEP 4: this has a bug. It should return a new list with "Intro" first.
    new = playlist
    new.insert(0, "Intro")
    return new


def remove_duplicates(playlist):
    # STEP 5 (challenge): return a new list with each title once, in order.
    pass


# ---- Checks: don't change below this line ----
def check(label, got, want):
    if got == want:
        print("PASS", label)
    else:
        print("FAIL", label, "| got", got, "| want", want)


def run_checks():
    songs = ["Halo", "Faded"]
    other_name = songs
    check("1a same list", same_list(songs, other_name), True)
    check("1b copy is not the same list", same_list(songs, songs.copy()), False)

    out = safe_add(songs, "Yellow")
    check("2a safe_add result", out, ["Halo", "Faded", "Yellow"])
    check("2b songs unchanged", songs, ["Halo", "Faded"])

    mix = ["Halo", "Faded", "Halo"]
    out = safe_remove(mix, "Halo")
    check("3a safe_remove result", out, ["Faded", "Halo"])
    check("3b original unchanged", mix, ["Halo", "Faded", "Halo"])
    out = safe_remove(mix, "Zap")
    check("3c missing title: equal list", out, mix)
    check("3d missing title: a new list", out is mix, False)

    short = ["Halo", "Faded"]
    out = with_intro(short)
    check("4a with_intro result", out, ["Intro", "Halo", "Faded"])
    check("4b original unchanged", short, ["Halo", "Faded"])

    dups = ["A", "B", "A", "C", "B"]
    out = remove_duplicates(dups)
    check("5a remove_duplicates result", out, ["A", "B", "C"])
    check("5b original unchanged", dups, ["A", "B", "A", "C", "B"])


if __name__ == "__main__":
    run_checks()

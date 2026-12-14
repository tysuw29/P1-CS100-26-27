# Period 1 | Unit 4 Lesson 1B | Find It, Test It
songs = ["Jazz", "Pop", "Jazz"]

# Code along: return the first matching index, or None if missing.
def first_position(songs, title):
    if title in songs:
        return songs.index(title)
    return None

# On your own: return how many times the title appears.
def copies_in_playlist(songs, title):
    return songs.count(title)

# Write and run the Jazz test together. Then write the Rock test yourself.
if __name__ == "__main__":
    print(first_position(songs, "Jazz"))
    print(first_position(songs, "Rock"))
    print(copies_in_playlist(songs, "Jazz"))
    print(copies_in_playlist(songs, "Rock"))
# Write and run your own count tests here.

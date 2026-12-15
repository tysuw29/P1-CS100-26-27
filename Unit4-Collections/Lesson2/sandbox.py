#def make_backup(playlist):
#   backup = playlist.copy()
#   backup.append("yellow")
#   return backup

def make_backup(playlist):
    playlist.append("yellow")
    return playlist

songs = ["Halo", "Faded"]
saved = make_backup(songs)
print(saved)
print()
class Playlist:
    def __init__(self, name):
        self.name = name 
        self.song = []

    def add_song (self, song):
        self.song.append(song)
        print(f"{song} has been added to the playlist ")

    def delete_song (self , song):
        if song in self.song:
            self.song.remove(song)
            print (f"{song} has been removed from the playlist ")
    
    def show_songs (self):
        print (f"song in the playlist {self.name} are : ")
        for song in self.song:
            print(f"- {song}")

my_playlist = Playlist("My Favorite Songs")
my_playlist.add_song("Bohemian Rhapsody")
my_playlist.add_song("Hotel California")
my_playlist.add_song("Stairway to Heaven")
my_playlist.add_song("eye of the tiger")
my_playlist.delete_song("Bohemian Rhapsody")
my_playlist.show_songs()
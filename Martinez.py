# Angela Sophia M. Martinez
class Song:
    def __init__(self, title, artist, album, duration, language):
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        self.language = language

    def __str__(self):
        return f"{self.title} - {self.artist}"

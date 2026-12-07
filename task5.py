class Audio:
    def __init__(self, name, length):
        if not isinstance(name, str) or name.strip() == "" or type(length) is not int or length <= 0:
            raise ValueError("некорректно заданы параметры аудиозаписи")
        self.name = name
        self.length = length

    def get_description(self):
        return f"Аудио:{self.name}, длительность:{self.length}."

class Song(Audio):
    def __init__(self, name, length, singer):
        if not isinstance(singer, str) or singer.strip() == "":
            raise ValueError("некорректно заданы параметры")
        super().__init__(name, length)
        self.singer = singer
    
    def get_description(self):
        return f"Песня:{self.name}, исполнитель:{self.singer}, длительность:{self.length}."

class Podcast(Audio):
    def __init__(self, name, length, author):
        if not isinstance(author, str) or author.strip() == "":
            raise ValueError("некорректно заданы параметры")
        super().__init__(name, length)
        self.author = author
    
    def get_description(self):
        return f"Подкаст:{self.name}, ведущий: {self.author}, длительность:{self.length}."

class Player:
    def __init__(self):
        self.tracks = []
        self._volume = 50
        self.now = 0

    # метод чтения
    @property
    def volume(self):
        return self._volume

    # метод записи
    @volume.setter
    def volume(self, value):
        if type(value) is int and 0 <= value <= 100:
            self._volume = value
        else:
            raise ValueError("Громкость должна быть целым числом от 0 до 100")

    def add_track(self, track):
        self.tracks.append(track)

    def sum_length(self):
        return sum(track.length for track in self.tracks)

    def get_next(self):
        if self.now > len(self.tracks) - 1:
            return None
        else:
            now_track = self.tracks[self.now]
            self.now += 1
            return now_track.get_description()





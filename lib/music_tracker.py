class MusicTracker():

    def __init__(self):
        self._track_list = list()
    
    def add_track(self, track:str) -> None:

        if type(track) is not str:
            raise TypeError("This doesn't look like a track name, this function accepts only strings")
        elif not track or not track.strip():
            raise Exception("The track name is missing, text is empty")
        elif track in self._track_list:
            raise Exception("This track is already in the list")
        

        self._track_list.append(track)
    
    def list_track(self) -> list:
        if len(self._track_list) < 1:
            raise Exception("List is empty, add tracks to be able to view it")

        return self._track_list
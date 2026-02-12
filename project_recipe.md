## 1. Describe the Problem

As a user
So that I can keep track of my music listening
I want to add tracks I've listened to and see a list of them.

## 2. Design the Class Interface

```python

class MusicTracker:

    # User-facing properties:
    #   None

    def __init__(self):
        # Parameters:
        #   None
        # Returns:
        #   None
        # Side effects:
        #   Sets the private track list property of the self object
        pass
    
    def add_track(self, track):
        # Parameters:
        #   track: string representing the music track
        # Returns:
        #   None
        # Side effects:
        #   Adds the music track to the track list
        pass
    
    def list_track(self):
        # Parameters:
        #   None
        # Returns:
        #   added tracks as a list
        # Side effects:
        #   None
        pass
```

## 3. Create Examples as Tests

_Make a list of examples of how the class will behave in different situations._

```python
"""
Given a string representing the music track
#add_track adds the track to the list
"""
music_tracker = MusicTracker()
music_tracker.add_track("The Beatles - Yellow Submarine") adds the track to the track_list

"""
Given an empty string
#add_track raises an Exception with a message "The track name is missing, text is empty"
"""
music_tracker = MusicTracker()
music_tracker.add_track("") raises an Exception

"""
Given the data of non-string type
#add_track raises a TypeError with a message "This doesn't look like a track name, this function accepts only strings"
"""
music_tracker = MusicTracker()
music_tracker.add_track(12345) raises an TypeError

"""
Given a string representing a track name that already exists in the list
#add_track raises an Exception with the message "This track is already in the list"
"""
music_tracker = MusicTracker()
music_tracker.add_track("The Beatles - Yellow Submarine") adds the track to the track_list
music_tracker.add_track("The Beatles - Yellow Submarine") raises an Exception

"""
Given a list with the tracks
#list_track returns a list of added tracks in a form of a list
"""
music_tracker = MusicTracker()
music_tracker.add_track("The Beatles - Yellow Submarine") adds the track to the track_list
music_tracker.add_track("T.A.T.u. - All about us") adds the track to the track_list
music_tracker.list_track() => ["The Beatles - Yellow Submarine", "T.A.T.u. - All about us"]

"""
Given an empty list
#list_track raises Exception with a message "List is empty, add tracks to be able to view it"
"""
music_tracker = MusicTracker()
music_tracker.list_track() raises an Exception
```

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._

from lib.music_tracker import *
from pytest import raises

def test_add_track_and_list():
    test_music_tracker = MusicTracker()
    song_example = "The Beatles - Yellow Submarine"

    test_music_tracker.add_track(song_example)
    result = test_music_tracker.list_track()
    assert len(result) == 1 and result[0] == song_example

def test_add_track_empty_string():
    test_music_tracker = MusicTracker()
    error_message = "The track name is missing, text is empty"

    #Pass an empty string into the add_track method
    with raises(Exception) as err_one:
        test_music_tracker.add_track("")
    result_one = str(err_one.value)
    assert result_one == error_message

    #Pass a string with only the whitespaces into the add_track merhod
    with raises(Exception) as err_two:
        test_music_tracker.add_track("    ")
    result_two = str(err_two.value)
    assert result_two == error_message

def test_add_track_invalid_type():
    test_music_tracker = MusicTracker()
    error_message = "This doesn't look like a track name, this function accepts only strings"

    #Int
    with raises(TypeError) as type_err_int:
        test_music_tracker.add_track(15)
    result_type_err_int = str(type_err_int.value)
    assert result_type_err_int == error_message
    
    #Float
    with raises(TypeError) as type_err_float:
        test_music_tracker.add_track(1.5)
    result_type_err_float = str(type_err_float.value)
    assert result_type_err_float == error_message

    #Bool
    with raises(TypeError) as type_err_bool:
        test_music_tracker.add_track(True)
    result_type_err_bool = str(type_err_bool.value)
    assert result_type_err_bool == error_message

    #List
    with raises(TypeError) as type_err_list:
        test_music_tracker.add_track(list())
    result_type_err_list = str(type_err_list.value)
    assert result_type_err_list == error_message

def test_add_track_same_track_twice():
    test_music_tracker = MusicTracker()
    error_message = "This track is already in the list"
    song_example = "The Beatles - Yellow Submarine"

    with raises(Exception) as duplicate_err:
        test_music_tracker.add_track(song_example)
        test_music_tracker.add_track(song_example)
    result_duplicate_err = str(duplicate_err.value)
    assert result_duplicate_err == error_message

def test_list_track_return_list_with_tracks():
    test_music_tracker = MusicTracker()
    song_example_one = "The Beatles - Yellow Submarine"
    song_example_two = "T.A.T.u. - All about us"

    test_music_tracker.add_track(song_example_one)
    test_music_tracker.add_track(song_example_two)

    true_list = [song_example_one, song_example_two]

    result = test_music_tracker.list_track()

    assert type(result) is list

    assert result == true_list

def test_list_track_empty_list():
    test_music_tracker = MusicTracker()
    error_message = "List is empty, add tracks to be able to view it"

    with raises(Exception) as err_empty_list:
        test_music_tracker.list_track()
    
    result_err_empty_list = str(err_empty_list.value)

    assert result_err_empty_list == error_message
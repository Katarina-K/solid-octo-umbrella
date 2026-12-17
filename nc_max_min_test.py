def nc_max(list_of_numbers):
    if len(list_of_numbers)==0:
        return 0
    else:
        max = 0
        for i in list_of_numbers:
            if i>max:
                max=i
        return max


# tests

def test_if_there_is_no_value():
    list_of_numbers = []
    assert nc_max(list_of_numbers)==0

def test_if_there_is_a_value():
    list_of_numbers = [1]
    assert nc_max(list_of_numbers)==1

def test_max():
    list_of_numbers = [3, 7, 2, 9, 4]
    assert nc_max(list_of_numbers)==9


def test_ordered_empty():
    list_of_numbers=[]
    assert are_ordered(list_of_numbers)==False

def test_ordered_one_value():
    list_of_numbers=[2]
    assert are_ordered(list_of_numbers)==True

def test_ordered_many_false():
    list_of_numbers=[1, 5, 2, 8]
    assert are_ordered(list_of_numbers) == False

def test_ordered_many_true():
    list_of_numbers=[1, 2, 5, 8]
    assert are_ordered(list_of_numbers) == True


def are_ordered(list_of_numbers):
    if len(list_of_numbers) == 0:
        return False
    else:
        for i in range(len(list_of_numbers)-1):
            if list_of_numbers[i] < list_of_numbers[i+1]:
                continue
            else:
                return False
        return True
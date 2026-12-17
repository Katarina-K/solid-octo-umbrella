# Write a function called sum_args that accepts any number of arguments and adds them together.

# If given one argument, it should return that argument. If given no arguments, it should return 0.

# Example
# sum_args(1, 2, 3)
#   --> 6
# sum_args(5)
#   --> 5
# sum_args()
#   --> 0
# This is your first function with a variable number of arguments - look up Python's *args syntax with your pair if you haven't used it before.



def sum_args(*num):
    if len(num) == 0:
        return 0
    else:
        sum = 0
        for i in num:
            sum = sum + i
        return sum

def test_no_args():
    num = ()
    assert sum_args(*num) == 0

def test_one_arg():
    num = 5
    assert sum_args(num) >= 0

def test_many_args():
    num = (1, 2, 3)
    assert sum_args(*num) == 6
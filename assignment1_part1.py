class ListDivideException(Exception):
    pass

def list_divide(numbers, divide=2):
    count = 0
    for num in numbers:
        if num % divide == 0:
            count += 1
    return count

def test_list_divide():
    outcome = list_divide([1, 2, 3, 4, 5])
    if outcome != 2:
        raise ListDivide("Test 1 failed")

    outcome = list_divide([2, 4, 6, 8, 10])
    if outcome != 5:
        raise ListDivide("Test 2 failed")

    outcome = list_divide([30, 54, 63, 98, 100], divide=10)
    if outcome != 2:
        raise ListDivide("Test 3 failed")

    outcome = list_divide([])
    if outcome != 0:
        raise ListDivide("Test 4 failed")

    outcome = list_divide([1, 2, 3, 4, 5], 1)
    if outcome != 5:
        raise ListDivide("Test 5 failed")

    print("All tests passed!")

if __name__ == "__main__":
    try:
        test_list_divide()
    except ListDivide as e:
        print(f"Exception: {e}")

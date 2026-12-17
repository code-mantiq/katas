def alternate_case (string):

    for i, char in enumerate(string):
        if i % 2 == 0:
            return char.upper()
        else:
            return char.lower()

    return string



# test suite

def test_empty_string_returns_empty():
    assert alternate_case ("") == ""

def test_single_letter_returns_capitalised():
    assert alternate_case ("a") == "A"
    assert alternate_case ("k") == "K"

def test_two_letters_return_upper_then_lower():
    assert alternate_case ("ab") == "Ab"

def test_multiple_letters_return_alternated():
    assert alternate_case ("abcde") == "AbCdE"
       
       
       
       
       
       


 # return string[0].upper() + (string[1].lower())
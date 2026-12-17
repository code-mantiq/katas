def alternate_case (string):

    all_characters = ""

    for i, char in enumerate(string):
        if i % 2 == 0:
            all_characters += char.upper()
        else:
            all_characters += char.lower()

    return all_characters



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
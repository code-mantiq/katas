def count_veg (vegs, veg_type):

    total_veg = 0

    if not vegs or not veg_type:
        return 0

    for veg in vegs:
        if veg_type == veg["type"]:
            total_veg += veg["quantity"]

    return total_veg



# test suite

def test_empty_list_returns_zero():
    assert count_veg ([], "root") == 0

def test_correct_quantity_returns_for_single_veg():
    assert count_veg ([{"name": "carrot", "type": "root", "quantity": 3}], "root") == 3

def test_correct_quantity_returns_with_multiple_dict_entries():
    assert count_veg ([{"name": "carrot", "type": "root", "quantity": 3}, {"name": "parsnip", "type": "root", "quantity": 2}], "root") == 5

def test_empty_string_returns_zero():
    assert count_veg ([{"name": "carrot", "type": "root", "quantity": 3}, {"name": "parsnip", "type": "root", "quantity": 2}], "") == 0

def test_correct_quantity_returns_for_one_of_two_types():
    assert count_veg ([{"name": "carrot", "type": "root", "quantity": 3}, {"name": "parsnip", "type": "root", "quantity": 2}, {"name": "onion", "type": "bulb", "quantity": 2}], "root") == 5






# def test_vegs_without_type_property_returns_unknown():
#     assert count_veg ([{carrot}], "")
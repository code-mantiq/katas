def count_veg (vegs, veg_type):

    total_veg = 0

    if not vegs:
        return 0

    for veg in vegs:
        total_veg += veg["quantity"]

    return total_veg



# test suite

def test_empty_list_returns_nothing():
    assert count_veg ([], "root") == 0

def test_correct_quantity_returns_for_single_veg():
    assert count_veg ([{"name": "carrot", "type": "root", "quantity": 3}], "root") == 3

def test_correct_quantity_returns_with_multiple_dict_entries():
    assert count_veg ([{"name": "carrot", "type": "root", "quantity": 3}, {"name": "parsnip", "type": "root", "quantity": 2}]) == 5








# def test_vegs_without_type_property_returns_unknown():
#     assert count_veg ([{carrot}], "")
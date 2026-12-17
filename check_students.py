def check_students (students, cohort):

    classmates = True

    for student in students:
        if student["cohort"] != cohort:
            classmates = False
        
    return classmates

    # if len(students) > 1:
    #     if students[0]["cohort"] == cohort and students[1]["cohort"] == cohort:
    #         return True
    #     else:
    #         return False
    # elif students[0]['cohort'] == cohort:
    #     return True
    # else:
    #     return False


#test suite

def test_one_student_entry_returns_true():
    assert check_students ([{"name": "Nima", "cohort": "December"}], "December") == True

def test_two_student_entries_in_diff_cohort_return_false():
    assert check_students ([{"name": "Nima", "cohort": "December"}, {"name": "Asma", "cohort": "August"}], "December") == False

def test_multiple_student_entries_in_diff_cohort_return_false():
    assert check_students ([{"name": "Nima", "cohort": "December"}, {"name": "Asma", "cohort": "December"}, {"name": "Nour", "cohort": "September"}], "December") == False
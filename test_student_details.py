from student_details import student_details

def test_student_details():
    assert student_details("Rahul", "1AB23CS001", "ABC College", "Bangalore") == ("EShita", "1AB23CS001", "ABC College", "Bangalore")
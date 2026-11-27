from student_details import student_details

def test_student_details():
    assert student_details("Rahul", "1AB23CS001", "ABC College", "Bangalore") == "Name:Rahul\nUSN:1AB23CS001\nCollege:ABC College\nCity:Bangalore"
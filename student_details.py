import sys

def student_details(name, usn, college, city):
    print("Student Name:", name)
    print("USN:", usn)
    print("College:", college)
    print("City:", city)

    return name, usn, college, city


if __name__ == "__main__":
    name = sys.argv[1]
    usn = sys.argv[2]
    college = sys.argv[3]
    city = sys.argv[4]

    student_details(name, usn, college, city)
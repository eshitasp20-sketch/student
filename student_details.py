
import sys

def student_details(name, usn, college, city):
    result = f"Name: {name}\nUSN: {usn}\nCollege: {college}\nCity: {city}"
    print(result)
    return result


if __name__ == "__main__":
    name = sys.argv[1]
    usn = sys.argv[2]
    college = sys.argv[3]
    city = sys.argv[4]

    student_details(name, usn, college, city)

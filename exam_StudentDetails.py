def student_details(name, USN, college, city, course):
    return {
        "name": name,
        "USN": USN,
        "college": college,
        "city": city,
        "course": course
    }

name =input("Enter your name: ")
USN = input("Enter your USN: ")  
college = input("Enter your college name: ")
city = input("Enter your city name: ")
course = input("Enter your course name: ") 

display_details = student_details(name, USN, college, city, course)

print("\n-----STUDENT DETAILS-----")
print("Student name :", display_details["name"])
print("Student USN :", display_details["USN"])
print("Student college :", display_details["college"])
print("Student city :", display_details["city"])
print("Student course :", display_details["course"])

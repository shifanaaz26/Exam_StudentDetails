def student_details(name,USN,college,city)
  return{ "name"=name,
          "USN"=USN,
           "college"=college,
           "city" = city,}

name = input("enter your name:")
USN = int(input("enter your USN:")
college = input("enter your college name:")
city = input("enter your your city name:")

display_details = student_details(name,USN,college,city)

print("-----STUDENT DETAILS-----")
print("student name :",student_details[name])
print("student USN:",student_details[USN])
print("student college:",student_details[college])
print("student city:",student_details[city])

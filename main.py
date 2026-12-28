print("Wellcome to the program!")
name=str(input("Please enter your name: "))
age=int(input("Please enter your age: "))
college=str(input("Please enter your college name: "))
language=str(input("Please enter your favorite programming language: "))
recognized_language=str(input("Please enter a programming language you recognize: "))

print("data type of name:",type(name))
print("data type of age:",type(age))
print("data type of college:",type(college))
print("data type of language:",type(language))
print("data type of recognized_language:",type(recognized_language))

print("\n User Information:",name)
print("Age:",age)
print("College:",college)
print("Sign Language:",language)
print("Recognized sign Language:",recognized_language)
if recognized_language=="hello":
    print("You sign recognizes successfully.")
else:
    print("You sign does not recognize.")
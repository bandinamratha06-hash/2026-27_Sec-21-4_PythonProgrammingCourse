subjects = {
    "Python": 90,
    "Java": 85,
    "Maths": 95,
    "English": 80
}
print("Subject Names:")
for key in subjects.keys():
    print(key)
print("\nSubject Marks:")
for value in subjects.values():
    print(value)
print("\nSubject and Marks:")
for key, value in subjects.items():
    print(key, ":", value)

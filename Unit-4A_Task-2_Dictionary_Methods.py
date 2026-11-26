student = {
    "name": "Krishna",
    "age": 20,
    "course": "CSE"
}
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())
print("Name:", student.get("name"))
student.update({"age": 21, "city": "Guntur"})
print("After Update:", student)
student.pop("course")
print("After Pop:", student)

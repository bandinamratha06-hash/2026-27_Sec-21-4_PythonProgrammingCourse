list_data = [1, 2, 2, 3, 1, 4, 3]
unique = []

for i in list_data:
    if i not in unique:
        unique.append(i)

print("Original:", list_data)
print("Without duplicates:", unique)

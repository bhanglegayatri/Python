# nums = [1, 2, 3, 4, 5]
# squares = [x**2 for x in nums]
# print(squares)

# evens = [x for x in nums if x % 2 ==0]
# print(evens)

# words = ["apple", "banana", "cherry"]
# firts = [word[0] for word in words]
# print(firts)

# print([word for word in words if len(word) > 5])

# x = [1, 3, 4]
# y = [2, 5, 6]

# xy = [(a,b) for a in x for b in y]
# print(xy)

# odd = [x**2 for x in nums if x % 2 != 0]
# print(odd)

# length  = [len(word) for word in words]
# print(length)

# words_b = [word for word in words if word.endswith('y')]
# print(words_b)

# even_pairs = [(a, b) for a in x for b in y if (a+b) % 2 == 0]
# print(even_pairs)

# matrix = [(1, 2), (2, 3), (4, 3)]

# flat = [num for row in matrix for num in row]
# print(flat)

# for row in matrix:
#     for num in row:
#         print(num)

# print("Ascii value of A->",ord('A'))

# print("Character of 90-> ", chr(90))

# # Dictionary Comprehension
# square_number = {x: x**2 for x in range(1, 5) if x % 2 == 0}
# print(square_number)

# s = "HellO"
# char_asci = {char: ord(char) for char in s}
# print(char_asci)

# student = {
#     "name": "Alice Groove",
#     "age": 21,
#     "grades": [88, 92, 79],
#     "is_enrolled": True
# }

# # swapped  = {k: v for v, k in student.items() if isinstance(v, (str, int, bool))}
# # print(swapped)
# # # swapped = {value : key for key, value in student.items()}
# # # print(swapped)

# swapped = {v: k for k, v in student.items() if isinstance(v, (str, int, bool))}
# print(swapped)

newDict = {
    1: "Gayatri",
    2: "Kaveri",
    3: "Namrata",
    4: "Shweta"
}

swappedDict = {key: value for key, value in newDict.items()}
print(swappedDict) 
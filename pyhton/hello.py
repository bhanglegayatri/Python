# name = "Gayatri"
# age = 21
# marks = 91.23
# name = input("What is your name: ")
# print("Hello, python workd..")
# print(name, age, marks)

# num1 = float(input('Enter a number: '))
# num2 = float(input('Enter a another nunber: '))
# sum = num1 + num2
# print("Addition is : ",sum)

print("List In python")
nums = [11,22,22,42]
print(nums)

cnt =0
for i in nums:
    cnt+=1
    print(cnt," ")
    print(i, " ")

print("Length of list",len(nums))

i=0
print("while loop")
while i < len(nums):
    print(nums[i])
    i = i+1

new_Set= {1,2,2,4,6,8}
print(new_Set)

print("Dictionary in Python")
new_dict = {"name": "John", "age": 24, "Profession": "SQL Dev"}
print(new_dict)
print(len(new_dict))

for x in new_dict:
    print(new_dict[x])

for k in new_Set:
    print(k)

new_Set[3] = 9
print(new_Set)
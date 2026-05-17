name = input("Please enter your name: ")
student_id = input("Please enter your Student ID: ")

num1 = int(input("Please enter a whole number: "))
num2 = int(input("Please enter a different second whole number: "))

multiply = num1 * num2
divide = num1 / num2
add = num1 + num2

print("The result of", num1, "times", num2, "is:", format(multiply, ".2f"))
print("The result of", num1, "divided by", num2, "is:", format(divide, ".2f"))
print("The result of", num1, "plus", num2, "is:", format(add, ".2f"))

if num1 > num2:
    print("Number 1 is larger than Number 2")
else:
    print("Number 2 is larger than Number 1")

print(name)
print(student_id)

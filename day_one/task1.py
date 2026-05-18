# Task 1
number = 10
start = 5
end = 15
print(number >= start and number <= end)

# Task 2
age = 70
have_coupon = False
print((age < 18) or (age > 65) or have_coupon)

# Task 3
name = "Ehdaa"
print("Hello, " + name + "!")

# Task 4
full_name = "Ehdaa Salah"
print(full_name[0] + full_name.split()[-1][0])

# Task 5
name = "Ehdaa"
age = 22
print(name + " is " + str(age) + " years old.")

# Lab 1
word = "mobile"
result = ""
for ch in word:
    if ch not in "aeiouAEIOU":
        result += ch
print(result)

# Lab 2 
text = "This is python  "   
letter = "i"

positions = []
for i in range(len(text)):
    if text[i] == letter:
        positions.append(i)

print(positions)
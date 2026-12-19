# 1

# string = input("Enter something here in text: ").strip().lower()
# count_vowels = string.count('a') + string.count('e') + string.count('i') + string.count('o') + string.count('u')
# print("No of vowels: ", count_vowels)

# 2

# import string

# string_ = input("Enter something here in text: ")
# digits = '0123456789' # Or use string.digits
# lowercase = string.ascii_lowercase
# uppercase = string.ascii_uppercase

# print("Count of lowercase: ", sum(string_.count(x) for x in lowercase))
# print("Count of uppercase: ", sum(string_.count(x) for x in uppercase))
# print("Count of digits: ", sum(string_.count(x) for x in digits))
# print("Count of spaces: ", string_.count(" "))

# 3

# string = input("Enter your text here: ")
# print(string[len(string)-1] + string[1:len(string)-1] + string[0])

# 4

# string = input("Enter your text here: ")
# print(string[::-1])

#5 

# input = input("Enter your text here: ")
# new_str = input[1:] + input[0]
# print("New String: ", new_str)

# input = input("Enter your text here: ")
# string = list(input)
# frst_chr = string.pop(0)
# string.append(frst_chr)
# new_str = "".join(string)

# print("Old Str: ", input)
# print("New String: ", new_str)

# # 6

# full_name = input("Enter your name: ")

# print(f"{full_name[0]} . {full_name[full_name.index(" ") + 1]} . {full_name[full_name.rindex(" ") + 1]}") 

# 7

# string = input("Enter a text: ")

# if(string == string[::-1]):
#     print("It is a plaindrome")
# else:
#     print("It is not a palindrome")

#8 

# string = input("Enter a text: ")

# print(string[0:])
# print(string[1:] + string[0])
# print(string[2:6] + string[:2])
# print(string[3:5] + string[:3])
# print(string[4] + string[:4])
# print(string[0:])

#9

password = input("Enter a password: ")

if len(password) < 8:
    print("Password must be of atleast 8 characters!")
elif not any(c.islower() for c in password):
    print("Password must contain one lowercase")
elif not any(c.isupper() for c in password):
    print("Password must contain one uppercase")
elif not any(c.isdigit() for c in password):
    print("Password must contain one digit")
else:
    print("Password is okay!")

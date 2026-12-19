1

list_of_products = list()

print("Enter 5 products")

for i in range(1,6):
    elem = input(f"{i} : ")
    list_of_products.append(elem)


print(list_of_products[0:len(list_of_products): 2])

# 2

list_of_products = list()

print("Enter 5 products")

for i in range(1,6):
    elem = input(f"{i} : ")
    list_of_products.append(elem)


print(list_of_products[::-1])


# 3


list_of_products = list()

for i in range(1,6):
    elem = input(f"{i} : ")
    list_of_products.append(elem)

# # or

input_numbers = list(input("Enter numbers(without spaces) : "))
input_numbers.sort()
print("Maximum Value: ", input_numbers[len(input_numbers)-1])

# 4

lst = [1,2,3,4,5,6]

last = lst[-1]


for i in range(len(lst) - 1, 0, -1):

    lst[i] = lst[i - 1]

lst[0] = last

print(lst)

# 5

sentence = input("Enter a sentence: ")
word = input("Enter the word to delete: ")

words = sentence.split()

new_words = []

for w in words:
    if w != word:
        new_words.append(w)

result = " ".join(new_words)

print("New string:", result)

# 6

date = input("Enter date (mm/dd/yyyy): ")

months = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

month, day, year = date.split("/")

month_name = months[int(month) - 1]

print(month_name, int(day), ",", year)

# 7

def capitalize_words(sentence):
    new_string = sentence.title()
    return new_string

text = input("Enter a sentence: ")

result = capitalize_words(text)

print(result)

# 8

matrix = [
    [10, 12, 10],
    [5, 15, 11],
    [20, 23, 20]
]

for i in range(len(matrix)):
    total = 0

    for j in range(len(matrix[i])):
        total += matrix[i][j]

    print("Sum of row", i + 1, "=", total)

# 9

A = [
    [1, 2, 3],
    [4, 5, 6]
]

B = [
    [7, 8, 9],
    [10, 11, 12]
]

result = []

for i in range(len(A)):
    row = []

    for j in range(len(A[0])):
        row.append(A[i][j] + B[i][j])

    result.append(row)

print("Sum of matrices:")

for row in result:
    print(row)

# 10

A = [
    [1, 2, 3],
    [4, 5, 6]
]

B = [
    [7, 8],
    [9, 10],
    [11, 12]
]

result = []

for i in range(len(A)):
    row = []

    for j in range(len(B[0])):
        total = 0

        for k in range(len(B)):
            total += A[i][k] * B[k][j]

        row.append(total)

    result.append(row)

print("Multiplication of matrices:")

for row in result:
    print(row)



####1...What is sorted() in Python?:

####    The sorted() function in Python returns a
####    new sorted list from the items in any iterable
####    (like lists, tuples, dictionaries, etc.),
####    without changing the original data.
####
##
##data = [(1, 3,5), (2, 1,6), (5, 2,2)]
##
### Sort by second item in each tuple
##sorted_data = sorted(data, key=lambda x: x[1])
##
##print(sorted_data)  # Output: [(2, 1), (5, 2), (1, 3)]
##
##
##
##data = [(1, 3,5), (2, 1,6), (5, 2,2)]
##
### Sort by third item in each tuple
##sorted_data = sorted(data, key=lambda x: x[2])
##
##print(sorted_data)  # Output: [(5, 2, 2), (1, 3, 5), (2, 1, 6)]
##
##
##
##students = {
##    'Alice': 88,
##    'Bob': 95,
##    'Charlie': 78,
##    'David': 92
##}
##
### Sort by scores (values) in ascending order
##sorted_students = sorted(students.items(), key=lambda x: x[1])
##
##print(sorted_students)
## Output: [('Charlie', 78), ('Alice', 88), ('David', 92), ('Bob', 95)]
##
##
##students = {
##    'Alice': 88,
##    'Bob': 95,
##    'Charlie': 78,
##    'David': 92
##}
##
### Sort by scores (values) in ascending order
##sorted_students = sorted(students.items(), key=lambda x: x[0])
##
##print(sorted_students)
### Output: [('Charlie', 78), ('Alice', 88), ('David', 92), ('Bob', 95)]
##
####
##
##
##
##
##students = {
##    'Alice': {'score': 88, 'age': 26},
##    'Bob': {'score': 95, 'age': 23},
##    'Charlie': {'score': 78, 'age': 22},
##    'David': {'score': 92, 'age': 24}
##}
##
### Add a new student
##students['Eva'] = {'score': 85, 'age': 21}
##
### Sort by score ascending
##sorted_by_score = sorted(students.items(), key=lambda x: x[1]['score'])
##print("Sorted by score:", sorted_by_score)
####
##### Sort by age ascending
##sorted_by_age = sorted(students.items(), key=lambda x: x[1]['age'])
##print("Sorted by age:", sorted_by_age)
##
##






##
##def verify_password(n):
##    A = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
##    a = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
##    num = [1, 2, 3, 4, 5, 6, 7, 8, 9]
##    s = ['@', '$', '#']
##    
##    c1 = c2 = c3 = c4 = 0 
##   
##    if 6 <= len(n) <= 16:
##        for i in n:
##            if i in A:  
##                c1 += 1
##            elif i in a: 
##                c2 += 1
##            elif i.isdigit():
##                c3 += 1
##            elif i in s: 
##                c4 += 1
##    else:
##        print("Password must be between 6 and 16 characters.")
##        return
##    
##    if c1 == 0:
##        print("Password must contain at least one capital letter.")
##    elif c2 == 0:
##        print("Password must contain at least one small letter.")
##    elif c3 == 0:
##        print("Password must contain at least one number.")
##    elif c4 == 0:
##        print("Password must contain at least one symbol.")
##    else:
##        print("Password is valid.")
##
##n = input("Enter a PASSWORD: ")
##verify_password(n)

##import string
##
##def verify_password(n):
##    A=list(string.ascii_uppercase)
##    a=list(string.ascii_lowercase)
##    num=list(range(0,10))
##    symbol=list(string.punctuation)
##
##    c1 = c2 = c3 = c4 = 0
##
##    if 6 <= len(n) <= 16:
##        for i in n:
##            if i in A:
##                c1 += 1
##            elif i in a:
##                c2 += 1
##            elif i.isdigit():
##                c3 += 1
##            elif i in s:
##                c4 += 1
##    else:
##        print("❌ Password must be between 6 and 16 characters.")
##        return
##
##    if c1 == 0:
##        print("❌ Password must contain at least one capital letter.")
##    elif c2 == 0:
##        print("❌ Password must contain at least one small letter.")
##    elif c3 == 0:
##        print("❌ Password must contain at least one number.")
##    elif c4 == 0:
##        print("❌ Password must contain at least one symbol.")
##    else:
##        print("✅ Password is valid.")
##
### Ask how many passwords to check
##count = int(input("How many passwords do you want to verify? "))
##
##for i in range(count):
##    print(f"\nPassword {i+1}:")
##    password = input("Enter a PASSWORD: ")
##    verify_password(password)

##import string
##
##A=list(string.ascii_uppercase)
##a=list(string.ascii_lowercase)
##num=list(range(0,10))
##symbol=list(string.punctuation)
##print("uppercase",A)
##print("lowercase",a)
##print("num",num)
##print("symbol",symbol)




##numbers = [10, 25, 8, 45, 30]
##
##largest = second_largest = float('-inf')
##
##for num in numbers:
##    if num > largest:
##        second_largest = largest
##        largest = num
##    elif largest > num > second_largest:
##        second_largest = num
##
##print("Second largest number is:", second_largest)

####using sorted function

##number=[10,25,8,45,30]
##sorted_number=sorted(number,reverse=True)
##sorted_largest=sorted_number[1]
##print(sorted_largest)

####using sorted with set function(remove duplicates values)

number=[10,25,20,45,45,40]
print("number",number)

unique_number=list(set(number))
print("unique_number",unique_number)

unique_number.sort(reverse=True)
print("unique_number sort",unique_number)

sorted_largest=unique_number[1]
print(sorted_largest)
















































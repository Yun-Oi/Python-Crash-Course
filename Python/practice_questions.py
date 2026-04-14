
# #Q1. 
# num1 = float(input("eneter num1: "))
# num2 = float(input("eneter num2: "))

# print(num1 + num2)

# #Q2.
# side_length = float(input("enter the length: "))
# area = side_length*side_length
# print("area of the square is: ", area)


# #Q3.
# first = float(input("enter your first number: "))
# second = float(input("enter your second number: "))
# avg = (first + second )/2
# print("the avg of the 2 numbers is: ", avg)

# # Q4.
# a = int(input("enter a: "))
# b = int(input("enter b: "))
# print(a>=b) 

# # Q5.
# user = input("enter your name: ")
# print(len(user))

# # Q6.
# money = "10$ is sufficient for my client but 100$ is too much"
# print(money.count("$"))

# # Q7.
# num = int(input("enter your number: "))

# if( num % 2 == 0):
#     print("your number is even")
# else:
#     print("your number is odd")

# # Q8.
# a = int(input("enter you num1: "))
# b = int(input("enter you num2: "))
# c = int(input("enter you num3: "))

# if(a >= b and a >= c):
#     print("greatest num is: ", a)
# elif(b >= c):
#     print("greatest num is: ", b)
# else:
#     print("greatest number is: ", c)

# # HW
# a = int(input("enter you num1: "))
# b = int(input("enter you num2: "))
# c = int(input("enter you num3: "))
# d = int(input("enter you num4: "))

# if( a >= b and a >= c and a >= d):
#     print("the greatest num1 is  ", a)
# elif(b >= c and b >= d):
#     print("the greatest num2 is  ", b)
# elif(c >=d):
#     print("the greatest num3 is  ", c)
# else:
#     print("the greatest num4 is  ", d)


# # Q9.

# sankhya = int(input("enter your number: "))
# if(sankhya % 7 == 0):
#     print("this number is divisible by 7 --> ", sankhya)
# else:
#     print("this number is not divisble by 7 --> ", sankhya)



# # Q10.
# list = [] 
# film = input("enter your fav 1st film: ")
# list.append(film)
# film = input("enter your fav 2nd film: ")
# list.append(film)
# film = input("enter your fav 3rd film: ")
# list.append(film)
# print(list)

# # Q11. #palindrom concept
# list1 = [ 1, 2, 1]
# list2 = [1,2,3]
# copy_list = list1.copy() 
# list1.reverse() 
# copy_list2 = list2.copy()
# list2.reverse()

# if(copy_list == list1):
#     print("list 1 is a palindrome")
# else:
#     print("list 1 is not a palindrome")


# if(copy_list2 == list2):
#     print("list2 is a palindrome")
# else:
#     print("list 2 is not a palindrome")

# # Q12.
# tuple = ("C","D","A","A","B","B","A")
# print("No. of students with Grade A is: ", tuple.count("A"))

# # Q13.
# data = ["C","D","A","A","B","B","A"]
# sorted_data = data.sort()
# print("the sorted version of this data is: ", data )


# # Q14.
# dict = {
#     "table" : ["a piece of furniture" , "word of history"],
#     "cat" : "a small animal"
# }

# # Q15.
# subjects = {"python", "java", "c++" , "python", "javascript","java", "python", "java", "c++","C"}
# print(len(subjects))

# # 16.
# scorecard = {}
# P = int(input("enter you phy marks: "))
# C = int(input("enter you chem marks: "))
# M = int(input("enter you math marks: "))

# scorecard["Phy"] = P
# scorecard["Chem"] = C
# scorecard["Math"] = M

# print(scorecard)

# # Q17.
# values = {
#     ("float", 9.0),
#     ("int", 9)
# }
# print(values)
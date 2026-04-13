age = input("enter your age: ")
# print("you look so young at ", age)
print(type(age), age)
# print(2+age) #we cant do this becuase of # the input value always gives a STRING 

# if we type cast the input itself then we can use it as a int or float

val = float(input("give some number "))
print(type(val), val)
print(42+val)

# example

name = input("enter your name: ")
umar = input("enter your age: ")
# marks = input("enter marks")

print("Hello Mr " + name.upper() + ", " + "Happy " + umar +"th " + "Birthday ")
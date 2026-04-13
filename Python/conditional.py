# if elif else

# the gap of 4 spaces after writing if, elif, else --> INDENTATION

age = int(input("enter your age: "))

if(age >= 18):
    print("You are eligible for an License")


light  = input("COLOR OF TRAFFIC LIGHT: ")

if(light == "red" or "RED"):
    print("stop")
elif(light == "green"):
    print("go")
elif(light == "yellow"):
    print("wait")

# elif --> only works when if statment is FALSE

num =  5

if(num > 2):
    print("num greater than 2")
elif(num >3):
    print("number is greater than 3")

#else can be used on last time when all the conditions are failing

light  = "blue"

if(light == "red"):
    print("stop")
elif(light == "green"):
    print("go")
elif(light == "yellow"):
    print("wait")
else:
    print("light is broken")


umar = 16

if(umar >= 18):
    print("you can vote")
else:
    print("sorry, you aren't eligible for voting yet")


marks = int(input("please enter your marks: "))
if(marks >= 90 ):
    print("your Grade is A")
elif(80<= marks < 90):
    print("your Grade is B")
elif(70<= marks < 80):
    print("your Grade is C")
elif(60< marks < 70):
    print("your Grade is D")
else:
    print("YOU FAILED!")

#NESTING --> if inside if
year = 94
if(year >= 18):
    if(year >=80):
        print("cannot drive")
    else:
        print("can drive")
else:
    print("cannot drive")
























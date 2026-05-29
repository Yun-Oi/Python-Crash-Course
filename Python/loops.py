# While Loop --- jab tak condition sahi h tab tak output will be TRUE and the code will run until its false

# count = 1  # iterator
# while count <= 5: # iteration
#     print("Hello")
#     count += 1


# i = 1
# while i <= 5:
#     print("namaste", i)
#     i += 1

# j = 5 
# while j >= -1:
#     print(j)
    # j  -= 1 


# loops k questions 

# 



# # # Q1.
# n = 1
# while n <= 100:
#     print(n)
#     n += 1


# # Q2.
# n2 = 100
# while n2 >=1:
#     print(n2)
#     n2 -= 1

# # # Q3.
# i = int(input("enter number : "))
# n = 1
# while n <= 10:
#     print(i ,  "* " , n,  "=", i * n)
#     n += 1

# # Q4.
# list = [1,4,9,16,25,36,49,64,81,100]
# x = 0
# while x < len(list):
#     print(list[x])
#     x += 1

# # Q5.

# num = (1,4,9,16,25,36,49,64,81,100)
# x = 36
# i = 0
# while  i < len(num):
#     if(num[i] == x):
#         print("number matched: ", x )
#         break
#     i += 1

# or

# tuple = (1,4,9,16,25,36,49,64,81,100)
# n = int(input("enter your number: "))
# x = 0
# while x < len(tuple):
#     if(tuple[x] == n):
#         print("number matched ", n)
#         break ## i didnt thought but it breaks the command  and ends the loop entirely
#     x += 1
# else:
#     print("no number found")


# -----------------------------------------------------------------------
# Break -- it breaks the loop

# Continue -- it skips the loop

# directly odd number print
# i = 1
# while i <= 10:
#     if(i % 2 == 1):
#         print(i)
#     i += 1


# # using continue term
# i = 1
# while i <= 10:
#     if(i % 2 == 0):
#         i += 1 # for even if the value of i satisfies with the condition we add +1 then continue the loop from the start
#         continue
#     print(i)    
#     i += 1 # if the value of i is odd then to continue the loop runing we add +1 to the i.




# # For Loop ---> sequential travel, for travesing list, string , tuple.

# list = [1,2,3,4,5,6]
# veggie = ["potato", "brijal", "ladyfinger"]
# data = "aakarsh"


# # # for val in veggie:
# # #     print(val)
# # #     print(type(val))

# for char in data:
#     if(char == "s"):
#         print("loop is at second last position")
#         break
#     print(char)
# else:
#     print("end of looop")


# # Q6
# list = [ 1,4,9,16,25,36,49,64,81,100]
# for i in list:
#     print(i)

# Q7 this process is called linear search
# tuple = ( 1,4,9,16,25,36,49,64,81,100)
# x = 0
# n = 36
# for  i in tuple:
#     if(tuple[x] == 36): or we coulve used if(i == n)
#         print("number found ", n)
#         break
#     x+=1

# Range function 

# for i in range(10): #range (stop)
#     print(i)

# for i in range(2,5): #range(start, stop)
#     print(i)

# start is included and stop value isnt included

# for i in range(2,10,2): #(start, stop, step)
#     print(i)

    # step means ki pehele 2 print hoga and then the next value will be increased by 2 which means 2+2= 4 so 4 will be printed then 4+2 = 6

# for i in range(2,101,2):
#     print(i)
# print( "the number divisible by 2 are : ", len(range(2,101,2)))



# # Q1.
# for i in range(1,101):
#     print(i)

# # Q2.
# for i in range(100,0,-1):
#     print(i)

# # Q3.
# n = int(input("enter your num: "))
# for i in range(n,11*n,n):
#     print(i)

# n = 4
# x = 1 
# for i in range(4,44,4):
#     print(4,"x", x,"=",i)
#     x += 1

# for el in range(10):
#     print(el)
#     pass
# # print("ye duniya pitlam di")


# # Q
# by while loop 
# n = 7
# sum = 0
# i = 1

# while i <= n:
#     sum += i
#     i += 1
# print(sum)



# by for loop
# n = 5
# sum = 0
# for i in range(1 , n+1):
#     sum += i 
# print(sum)



# # Q
# n = 4
# fac = 1
# for i in range(1,n+1):
#     fac *= i
# print(fac)
import random
com = random.randint(1,100)

print(com)
tries =  0
while True:
    tries += 1
    num = int(input("enter your num: "))

    if num == com:
            print("congrats its the right num!!! ", "you have won in",tries ,"tries")
            break
    elif num > com:
            print("you are a little bit higher, go down")
    elif num < com:
            print("you are a little bit lower , go higher ")

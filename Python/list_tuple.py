# LIST: stores set of value
# store element of different types (integer, float, string)

# marks = [87,64,33,95,76,"Arjun"] #marks[0],marks[1]
# # print(type(marks))
# # print(marks[3])
# # print(len(marks))
# marks[0] = "hello" 
# print(marks)
# # List Slicing --> similar to string slicing
# #eg
# print(marks[1:4])
# print(marks[1:]) #it means till the end
# print(marks[:4]) # it mean from the begginig 

# #Negative Index is also present here
# print(marks[-3:-1])

#list methods

list = [2,1,3,5]
# list.append(65) # adds an element to the list
# print(list)

# list.sort() #ascending 
# print(list)
# # even strings can be arranged/sorted in alphabetical order
# list.sort(reverse=True) # descending
# print(list)

# list.reverse() # reverse the original list
# print(list)

# list.insert(1, 99) #insert a element at a specific index, left side value is index and right side is the value we want to add
# print(list)

# list.remove(1) #removing a value
# print(list)

# list.pop(2) # removing a value at a specific index
# print(list)


# Tuples ---> immutable sequence of value

# tuple = (2,1,3,5)
# print(type(tuple))
# print(tuple[0])
# print(tuple[0:]) # it means till the end
# print(tuple[:4]) # it mean from the begginig 

# # single element tuple
# tup = (1,) #---imp condtion

# tuple methods

tupl = (2,3,1,1)
print(tupl.index(1)) # find a specific element on a specific index

print(tupl.count(1)) # counts the number of time an element occurs


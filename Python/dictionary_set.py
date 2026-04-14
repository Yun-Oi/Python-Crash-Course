
dict = {
    "name" : "yun",
    "age" : "eighteen year old",
    "subjects" : ["python", "phy", "chem","maths"],
    "address" : (6,"grand square", "patna", "bihar"),
    "learning" : "coding",
    "is_adult" : True,
    "marks" : 94.4,
    "interest" : input("enter your interest"),
}
print(dict)

# it is mutable, there are not indexing  , dont allow duplicate key
dict["name"] = "yunoi" # chaning the key value
dict["surname"] = "king" # adding a key 

print(dict)


#empty dictionary
null_dict = {

}
null_dict["name"] = "ada lovelace"
print(null_dict)

# nesting dictionary 

student = {
    "name" : "rahul kumar",
    "subjects" : {
        "phy" : 94,
        "chem" : 84,
        "maths" : 98
    }
}

print(student)
print(student["subjects"])
print(student["subjects"]["chem"])



# dict  properties



print(student.keys()) # print all the keys
print(list(student.keys())) # makes the keys print in the form of a list -- and we can use the list properities and indexing in a dict.
print(len(student.keys()))

print(student.values()) # print all the values
print(student.items()) # print all the data in form of pairs in tuples


# we can even use indexing here to get indiviuald tuples like
pairs = (list(student.items()))
print(pairs[0])


# if the key is written wrong then
print(student["subjects1"]) #return --> ERROR
print(student.get("subjects1")) # it will return -- > NONE
# .get() gives value acccording to a specific key

student.update({
    "add":"delhi",
    "height" : "6'4''"
})
print(student)

# # SETS --- we can't store list and dictionary in sets
bunch= {1,2,3,4,5,6,7,8,9,110}
print(bunch)
print(type(bunch))

collection = set() # syntax for empyt set
print(type(collection))

# Set Methods

bunch.add(26) # adds an element
# print(bunch)

bunch.remove(110) # remove an elemnt
print(bunch)

bunch.clear() # empties the set
print(bunch)


# #hasable value means immutable valuese -- eg -- elements of set, tuples
# # unhasable eg -- dict, list, set

bunch.pop() # randomly removes a random value
print(bunch)

set1 = {1,2,3}
set2 = {3,4,5}
print(set1.union(set2))
print(set1.intersection(set2))

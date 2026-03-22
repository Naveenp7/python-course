# List is an build in data type that stores set of values.
# it can store elements of different types(int, float, str, etc..)

marks = [45, 56, 88, 90, 99, 30]
print(marks)
print(type(marks))
print(len(marks))


print(marks[2]) # it will show the index data from the list

# List Slicing : same as the string slicing
print(marks[1:4])
print(marks[1:])
print(marks[:4])
print(marks[-3:-1])


# List Method
list = [3, 1, 2]

list.append(4) # adds one elemet at the end [1, 2, 3, 4]
print(list)

list.sort() #sort in ascending order 
print(list)

list.sort(reverse = True) # reverse the list
print(list)

list2 = [10, 20, 30, 40] 
print(list2)
list2.insert(2, 90) #insert element at index here the 1st 2 is the index value and and the 90 is the value that is going to add the value of 2nd index to 90
print(list2)

list2.remove(10) # it will remove the value 10 from the list
print(list2)

list2.pop(2) # it will remove the particular index not the value as done in the remove()
print(list2)
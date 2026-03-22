#We use \n for making the string in an new line
str1 = "This is a string. \nThis can make the string in next line"
print(str1)

#We use \t for make tab space between string
str2 = "This is a string. \tThis can make the string in next line"
print(str2)

#concaticated string
str3 = "Naveen"
str4 = "Panekkat"
print("Concatinated:  ",str3+str4)

print("Length of the name Naveen:",len(str3)) #len() is used to find the length of an String

#Indexing
print("String Indexing: ", str3[0])


#Slicing - Accessing parts of a string: it is mainly used in Machine learing 
str5 = "Hello World"
print("Slicing Hello from 'Hello world': ",str5[6:11]) # here i had mention the index from 6 to 11

print("Skicing using the length: ", str5[6:len(str5)]) #here it used len() so it has finded the total length of the string and used that total len as index

print("Slicing but not mentioning the last index: ", str5[6:]) #using str5[6:] teh first index alone and not mentioning the last index is also valid and it randomly uses the last index as the next index value

print("Slicing but not mentioning the first index: ", str5[:5]) #same as above but not mentioning the first index




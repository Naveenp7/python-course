a = 5
b = 2
# Arithmetic operators

print("____Arithmetic Operators_____")

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b) # Floor division operator rounds the result down to the nearest whole number
print(a % b) # Modulo operator gives the remainder of the division
print(a ** b) # Exponentiation operator raises a to the power of b (5 to the power of 2 is 25)


# Relational operators

print("_____Relational Operators_____")

print(a == b) # False
print(a != b) #True
print(a >= b) #True
print(a <= b) #False
print(a < b) #False
print(a > b) #True

# assignment operators
print("_____Assignment Operators______")

num = 10
num = num + 10 #Also write as num += 10
print("num :", num) #num = 20


# Logical Operators
print("_____Logical Operators_____")

a = 50
b = 30
print(not False)
print(not True)
print(not (a > b))

val1 = True
val2 = True
val3 = False
val4 = False
print("and Operator: ", val1 and val2) #Output will be true if the the both variables are the same 
print("and operater: ", val2 and val3) # output will be false if one variable is false
print("or operator: ", val1 or val3) # if one of the variable is true it will be written as true
print("or operator: ", val3 or val4) # if Both the variables are False it will written as False

print("or operator: ", (a == b) or (a > b)) # in this a==b is a false statement and a>b is an True statement 


# Dictionary are used to store data values in key:value pairs
# They are unordered, mutable(changeable), and don't allow duplicate keys

info = {
    "key" : "Value",
    "name" : "Naveen",
    "age" : 22,
    "is_adult" : True,
    "skills" : ["python","java","C", "R"]
}
# print(info)
# print(info["key"])
# print(info["skills"]) # This will help to print the dictionary values seperatly
info["name"] = "Naveen P" #It change the string from the name # It will overwrite
print(info["name"])


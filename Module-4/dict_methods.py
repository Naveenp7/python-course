# myDict.keys() Returns all keys 
# myDict.values() returns all values
# myDict.items() Return all (key, val) pairs as tuples
# myDict.get("key") Return the key according to values
# myDict.update(newDict) insert the specified items to the dictionary


student = {
    "name" : "Naveen",
    "subject" : {
        "Physics" : 78,
        "Chemistry" : 98,
        "Maths" : 67
    }
}
print(student.keys())
print(student.values())
print(student.items())
print(student.get("subject"))
student.update({"Roll No" : 51})
print(student)



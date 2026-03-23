"""
set.add(el) add an elements
set.remove(el) remove the elements 
set.clear() empties the set
set.pop() remove a random value
set.union(set2) combines both set values & returns new
set.intersection(set2) combines common values & return new
"""

collection = set()
collection.add(1)
collection.add(2)
collection.add(2)
collection.add("Naveen")
print(collection)


random = {"Naveen", "Deep Learning", "Machine", "YoLo", "OpenCV"}
print("Randomly Pop element:", random.pop())

set1 = {1, 2, 3}
set2 = {2, 3, 4}
print(set1.union(set2)) # {1, 2, 3, 4}
print(set1.intersection(set2)) # {2, 3}
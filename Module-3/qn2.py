#WAP to check if a list contains a palindrome of elements.
list = input("Enter the value:").split()
copy_list = list.copy() # the copy will first copy the list
copy_list.reverse() #using the above copy of the list, it will reverse the elements in above copy of the list
# with the reversed copy of the list it will compare the reversed copy and the original list and if both are equal it is palindrome

if(copy_list == list):
    print("Palindrome")
else:
    print("Not Palindrome")
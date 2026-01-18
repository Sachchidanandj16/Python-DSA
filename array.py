"""import array
val = array.array('i', [1, 2, 3, 4, 5])

print("Array elements: ")

for i in val: #this loop used only to get elements of array
    print(i, end=' ')

print() #to print in new line

for i in range(len(val)): #this loop used to get index of array
    print(f"Index {i} has value {val[i]}") #f string used to format string with variable values

for i in range(len(val)):
    print(val[i], end=' ') #end used to print in same line with space
"""
# The above code can also be written as below by importing only array module
"""
import array as arr

val = arr.array('i', [1, 2, 3, 4, 5])
print("Array elements: ")

for i in val: #this loop used only to get elements of array
    print(i, end=' ')

print() #to print in new line

for i in range(len(val)): #this loop used to get index of array
    print(f"Index {i} has value {val[i]}") #f string used to format string with variable values

for i in range(len(val)):
    print(val[i], end=' ') #end used to print in same line with space"""

# The above code can also be written as below by importing all from array module

from array import *

# val = array('i', [1, 2, 3, 4, 5])

'''
print("Array elements: ")

for i in val: #this loop used only to get elements of array
    print(i, end=' ')

print() #to print in new line

for i in range(len(val)): #this loop used to get index of array
    print(f"Index {i} has value {val[i]}") #f string used to format string with variable values

for i in range(len(val)):
    print(val[i], end=' ') #end used to print in same line with space

val.reverse() #to reverse the array
print("\nReversed array elements: ")

for i in range(0, len(val)):
    print(val[i], end=' ') #end used to print in same line with space
'''

# val.insert(5,6)
# print("\nArray elements after insertion:")
# print(val)

# newArray = array(val.typecode, (i*9 for i in val))

# newArray.pop() #removes from specific index otherwise Last element without index
# newArray.remove(36)

# for i in range(0, len(newArray)):
    # print(newArray[i],end=' ')


"""SLICING IN ARRAY"""

"""
arro = array('i',[2,4,6,8,10,12,14,16,18,20])
print("Original array:")
for i in range(len(arro)):
    print(arro[i], end=' ')

a = arro[2:8] #slicing from index 2 to 4 (4 not included) [start index:end index]
print("\nSliced array from index 2 to 7:")
for i in range(len(a)):
    print(a[i], end=' ')

print("\nReversed Array: ")
#reverse slicing

b = arro[::-1] #reverses the array
for i in range(len(b)):
    print(b[i], end=' ')

"""
# Create an array from user input without knowing size beforehand
"""
size = array('i',[])
n = int(input("Enter number of elements you want in array: "))

for i in range(0, n):
    size.append(int(input("Enter element:")))

print("The final array elements are: ")
for x in size:
    print(x, end=' ')
"""

# searching element in an array
"""
adr = array('i', [10, 20, 30, 40, 50, 60, 70, 80, 90, 100])

g = adr.index(100)
print(g) #prints index of element
"""
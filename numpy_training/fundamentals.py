import numpy as np

# this changes the value of the number inside the array
arr1 = np.dim([1, 2, 3, 4])
arr1 [0:2] = [2, 3] #2 is the limit of the changes, so starting from 0 to 2 number 
print(arr1)

# this do is to show the list of numbers to get into the last number
arr2 = np.linspace(-2, 2, steps = 5)
print(arr2)


arr3 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
arr4 = np.array([2, 3, 4, 1, 6, 7, 2, 3, 1, 92])

# this is to multiply two arrays and add them all
total = np.dot(arr3, arr4)
print(total)

multi_dim = np.array([[1, 2],[3, 4]])
print(multi_dim[[0][1]]) 
import numpy as np


array1 = np.array([[1, 2, 3, 5]])
array2 = np.array([[1], [2], [3], [4]])

print(array1.shape)#--> (1, 4)
print(array2.shape)#--> (4, 1)

print(array1*array2)
#-->
#[[ 1  2  3  5]
# [ 2  4  6 10]
# [ 3  6  9 15]
# [ 4  8 12 20]]

array3 = np.array([[1, 2, 3, 5, 6, 7]])
#print(array3*array2)-->Error
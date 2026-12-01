import numpy as np

array = np.array([1, 2, 3])
print(array + 1)#-->[2 3 4]
print(array - 2)#-->[-1  0  1]
print(array * 3)#-->[3 6 9]
print(array / 4)#-->[0.25 0.5  0.75]
print(array ** 5)#-->[  1  32 243]
print(np.sqrt(array))#-->[1.         1.41421356 1.73205081]
array_1 = np.array([1.1, 2.7, 3.9])
print(np.round(array_1))#-->[1. 3. 4.]
print(np.pi)#--> 3.141592653589793


radius = np.array([2, 4, 6])

print(np.pi * radius**2)#-->[ 12.56637061  50.26548246 113.09733553]



array1 = np.array([1, 2, 3])
array2 = np.array([4, 5, 6])

print(array1 + array2)#-->[5 7 9]
print(array1 - array2)#-->[-3 -3 -3]
print(array1 * array2)#-->[ 4 10 18]
print(array1 / array2)#-->[0.25 0.4  0.5 ]
print(array1 ** array2)#-->[  1  32 729]

scores = np.array([91, 55, 100, 73, 82, 64])
#print(scores < 60)#-->[False  True False False False False]
scores[scores < 60] = 0
print(scores)#--> [ 91   0 100  73  82  64]

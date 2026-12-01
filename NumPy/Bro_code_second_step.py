import numpy as np

array = np.array([[["A", "B", "C"], ["D", "F", "E"], ["R", "G", "I"]],
                  [["Q", "W", "E"], ["T", "Y", "U"], ["O", "P", "S"]],
                  [["H", "J", "K"], ["L", "Z", "X"], ["V", "N", "M"]]])

print(array.ndim)#-->3

print(array.shape)#--> (3, 3, 3)

#print(array[0][0][0])~print(array[0, 0, 0])
print(array[0, 0, 0])#-->A

word = array[0, 0, 0] + array[1, 2, 2] + array[1, 2, 2]
print(word)#--> ASS
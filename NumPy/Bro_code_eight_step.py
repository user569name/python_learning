import numpy as np

rng = np.random.default_rng()

print(rng.integers(low = 1, high = 7, size = (3, 2)))
#-->
#[[3 4]
# [5 6]
# [1 1]]
#np.random.seed(seed = 1)
print(np.random.uniform())#--> 0.3797259722216031
print(np.random.uniform(low = -1, high = 1, size = 3))#--> [0.12286216 0.60005346 0.02213884]



array = np.array([1, 2, 3, 4, 5])
rng.shuffle(array)
print(array)#--> [4 1 2 5 3]

fruits = np.array(["apple", "orange", "banana", "coconut", ""])
fruits = rng.choice(fruits, size = 3)
print(fruits)#--> ['apple' 'banana' 'banana']
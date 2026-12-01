import numpy as np

ages = np.array([[21, 17, 19, 20, 16, 30, 18, 65],
                   [39, 22, 15, 99, 18, 19, 20, 21]])
seredni_age = np.mean(ages)
students = ages[ages<seredni_age]
#print(students)

array_1 = np.array([1, 2, 3, 4, 5])
array_2 = np.array([6, 7, 8, 9, 10])
cum_1 = 2*array_1 + array_2**2
cum_2 = array_1*array_2
#print(cum_1)
#print(cum_2)



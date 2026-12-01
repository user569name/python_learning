import numpy as np

ages = np.array([[21, 17, 19, 20, 16, 30, 18, 65],
                   [39, 22, 15, 99, 18, 19, 20, 21]])
seredni_age = np.mean(ages)
students = ages[ages<seredni_age]
adults1 = ages[(ages >= 18) & (ages <= 65)]
adults2 = ages[(ages >= 18) | (ages <= 65)]
evens = ages[ages % 2 == 0]
print(students)#-->[21 17 19 20 16 18 22 15 18 19 20 21]
print(adults1)#-->[21 19 20 30 18 65 39 22 18 19 20 21]
print(adults2)#-->[21 17 19 20 16 30 18 65 39 22 15 99 18 19 20 21]
print(evens)#-->[20 16 30 18 22 18 20]

adults3 = np.where(ages >= 18, ages, 0)
print(adults3)
#-->
#[[21  0 19 20  0 30 18 65]
#[39 22  0 99 18 19 20 21]]


array_1 = np.array([1, 2, 3, 4, 5])
array_2 = np.array([6, 7, 8, 9, 10])
cum_1 = 2*array_1 + array_2**2
cum_2 = array_1*array_2
#print(cum_1)
#print(cum_2)
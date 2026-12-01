import matplotlib.pyplot as plt
import numpy as np
##print(plt.__version__)#-->3.11.2

x = [10, 11, 12, 13]
y = [15, 25, 20, 2]
#| | |
#v v v
x = np.array([10, 11, 12, 13])#Лучше и практичней писать так
y = np.array([15, 25, 20, 2])
plt.plot(x, y)#График
##plt.plot(y)#Ось x  по умолчанию с шагом 0.5
plt.show()#показать график
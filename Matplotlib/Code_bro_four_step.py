import matplotlib.pyplot as plt
import numpy as np

x = np.array([10, 11, 12, 13])
y_1 = np.array([15, 25, 20, 2])


##plt.grid()#--> Просто по умолчанию создаёт сетку

plt.grid(axis = "y",
         linewidth = 2,
         color = "lightgray", 
         linestyle = "dashed")
plt.plot(x, y_1)
plt.show()
import matplotlib.pyplot as plt
import numpy as np

x = np.array([10, 11, 12, 13])
y_1 = np.array([15, 25, 20, 2])
y_2 = np.array([30, 32, 7, 20])

plt.title("Class size",
          fontsize = 20,
          family = "Arial",
          fontweight = "bold",
          color = "#2d4cfc")

plt.xlabel("Index",
          fontsize = 20,
          family = "Arial",
          fontweight = "bold",
          color = "#8695eb")

plt.ylabel("Studets",#Заголовок
          fontsize = 20,#Размер шрифта
          family = "Arial",#Шрифт
          fontweight = "bold",#Толщина шрифта
          color = "#8695eb")#Цвет


plt.tick_params(axis = "both",
                colors = "#8695eb")#стилизация значения
plt.plot(x, y_1)
plt.plot(x, y_2)

plt.xticks(x)#Настраивает промежуток на оси x
plt.show()#показать график
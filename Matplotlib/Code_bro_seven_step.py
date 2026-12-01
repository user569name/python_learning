#Графики рассеевания
import matplotlib.pyplot as plt
import numpy as np


x1 = np.array([0, 1, 1, 2, 3, 4, 5, 6, 6, 7, 7, 8])#Часы учебы 
y1 = np.array([55, 60, 65, 62, 68, 70, 75, 78, 82, 85, 87, 88])#Результаты теста


x2 = np.array([0, 1, 2, 2, 3, 4, 5, 6, 6, 7, 8, 8])
y2 = np.array([50, 58, 65, 72, 68, 70, 75, 78, 88, 92, 95, 97])


plt.scatter(x1, y1,
             color = "skyblue",
             s = 200,
             label = "Класс А")
plt.scatter(x2, y2,
             color = "red",
             s = 200,
             label = "Класс Б")

plt.title("Результаты теста")
plt.xlabel("Часы потраченные на учебу")
plt.ylabel("Оценка")

plt.legend()

plt.show()
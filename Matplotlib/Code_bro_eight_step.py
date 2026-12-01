#Гистограммы
import matplotlib.pyplot as plt
import numpy as np

scores = np.random.normal(loc = 80,
                          scale = 10,
                          size = 100)
scores = np.clip(scores, 0, 100)
plt.hist(scores,
         bins = 10,
         color = "skyblue",
         edgecolor = "black")

plt.title("Результаты экзаменов")
plt.xlabel("Балл за экзамен")
plt.ylabel("Колличество учеников")
plt.show()
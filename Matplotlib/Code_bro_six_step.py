#Диограма
import matplotlib.pyplot as plt
import numpy as np

categories = np.array(["Freshmen", "Sophomores", "Juniors", "Senior"])
values = np.array([300, 250, 275, 225])
colors = ["#5c84e9", "#7eea60", "#e45c95", "#e06767"]
plt.pie(values,
        labels=categories,
        autopct = "%1.1f%%",#Формат записи доли
        colors = colors,# Цвет
        explode = [0.2, 0.2, 0.2, 0.2],#Смещение кусков
        shadow = True,#Наличие тени 
        startangle = 0)#Угол поворота
plt.title("Bro Cod!!!")

plt.show()
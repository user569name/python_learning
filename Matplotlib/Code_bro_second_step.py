import matplotlib.pyplot as plt
import numpy as np

x = np.array([10, 11, 12, 13])
y_1 = np.array([15, 25, 20, 2])
y_2 = np.array([30, 32, 7, 20])
line_style = dict(
        marker = ".",#Какую точку будем использовать
         markersize = 10,#Размер точки
         markerfacecolor = "#1cd3fc",#Цвета точек
         markeredgecolor = "#1cd3fc",#Цвета линий
         linestyle = "solid",#Как выглядит линия полноценно или пунктиром
         linewidth = 2#Толщина линии
         )#Можно заранее создать словарь с параметрами чтобы не возиться потом

#plt.plot(x, y_1, marker = ".",
#         markersize = 10,
#         markerfacecolor = "#1cd3fc",
#         markeredgecolor = "#1cd3fc",
#         linestyle = "solid",
#         linewidth = 2,
#        color = "#1c5bfc")#График
plt.plot(x, y_1, color = "#1c5bfc",**line_style)#График с уже ранее заданым стилем
plt.plot(x, y_2, color = "#e35656", **line_style)#График с уже ранее заданым стилем
plt.show()#показать график
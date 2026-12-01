import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


df = pd.read_csv("pokemons.csv")
type_count = df["Type1"].value_counts(ascending=True)

plt.barh(type_count.index, type_count.values, color = "#479ace", edgecolor = "black")
plt.title("Колличество покемонов каждого типа")
plt.xlabel("Колличество покемонов")
plt.ylabel("Тип")
plt.tight_layout()
plt.show()
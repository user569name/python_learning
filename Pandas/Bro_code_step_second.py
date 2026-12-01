import pandas as pd
#Реализация Series
calories = {"Day 1": 1750, "Day 2": 2100, "Day 3": 1700,}# словарь с данными
series = pd.Series(calories)# Данные как объект Series
series.loc["Day 3"] += 500# Добывляем к значению 3-его дня  
##print(series)
#-->
#Day 1    1750
#Day 2    2100
#Day 3    2200
#dtype: int64
##print(series.loc["Day 1"])#--> 1750
##print(series.loc["Day 2"])#-->2100
##print(series.loc["Day 3"])#-->2200
##print(series[series < 2000])
#-->
#Day 1    1750
#dtype: int64
import pandas as pd
#База
##Версия панды
##print(pd.__version__)
#-->3.1.1


#Объект Series
data = [10, 20, 30]
series = pd.Series(data, index = ['a', 'b', 'c'])
##print(series)
#-->
#a    10
#b    20
#c    30
#dtype: int64


#Вывод элемента по индексу
##print(series.loc['b'])#--> 20


#Замена значения по метке
series.loc['c'] = 40
##print(series)
#-->
#a    10
#b    20
#c    40
#dtype: int64

#Вывод элемента по индексу
##print(series.iloc[1])#--> 20


#Только нужные элементы
##print(series[series < 30])
#-->
#a    10
#b    20
#dtype: int64

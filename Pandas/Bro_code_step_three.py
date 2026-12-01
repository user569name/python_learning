import pandas as pd
#DataFrame
data = {
    "Name": ["Spongebob", "Patrick", "Squidward"],
    "Age": [30, 35, 50]
        }#Инициализация данных

df = pd.DataFrame(data, index = ["Employee 1", "Employee 2", "Employee 3"])# Создание объекта DataFrame
##print(df)
#-->
#                 Name  Age
#Employee 1  Spongebob   30
#Employee 2    Patrick   35
#Employee 3  Squidward   50
##print(df.loc["Employee 1"])
#--> 
#Name    Spongebob
#Age            30
#Name: Employee 1, dtype: object
##print(df.loc["Employee 2"])
#--> 
#Name    Patrick
#Age          35
#Name: Employee 2, dtype: object
##print(df.loc["Employee 3"])
#-->
#Name    Squidward
#Age            50
#Name: Employee 3, dtype: object
##print(df.iloc[0])
#--> 
#Name    Spongebob
#Age            30
#Name: Employee 1, dtype: object
##print(df.iloc[1])
#--> 
#Name    Patrick
#Age          35
#Name: Employee 2, dtype: object
##print(df.iloc[2])
#-->
#Name    Squidward
#Age            50
#Name: Employee 3, dtype: object

df["Job"] = ["Cook", "N/A", "Cashier"]#Добавление новой колонки
##print(df)
#-->
#                 Name  Age      Job
#Employee 1  Spongebob   30     Cook
#Employee 2    Patrick   35      N/A
#Employee 3  Squidward   50  Cashier
new_rows = pd.DataFrame([{"Name": "Sandy", "Age": 28, "Job": "Engineer"},
                         {"Name": "Eugene", "Age": 60, "Job": "Manager"}], 
                       index = ["Employee 4", "Employee 5"])#Инициализация новых столбцов
df = pd.concat([df, new_rows])#Добавление новых столбцов
##print(df)
#-->
#                 Name  Age       Job
#Employee 1  Spongebob   30      Cook
#Employee 2    Patrick   35       N/A
#Employee 3  Squidward   50   Cashier
#Employee 4      Sandy   28  Engineer
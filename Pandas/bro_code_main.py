import pandas as pd
###Первый степ(база)
'''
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
'''

###Второй степ(Реализация Series)
'''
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
'''

###Третий степ(DataFrame)
'''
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
'''


###Четвёртый степ(Importing)

'''
df = pd.read_csv("pokemons.csv")#(для json нужно: df = pd.read_json("pokemons.json")) Чтение файлов
##print(df)#Выводит не всё содержимое файда только 5 начальных и 5 конечных столбцов
#-->
#      No        Name    Type1   Type2  Height  Weight  Legendary
#0      1   Bulbasaur    Grass  Poison     0.7     6.9          0
#1      2     Ivysaur    Grass  Poison     1.0    13.0          0
#2      3    Venusaur    Grass  Poison     2.0   100.0          0
#3      4  Charmander     Fire     NaN     0.6     8.5          0
#4      5  Charmeleon     Fire     NaN     1.1    19.0          0
#..   ...         ...      ...     ...     ...     ...        ...
#145  146     Moltres     Fire  Flying     2.0    60.0          1
#146  147     Dratini   Dragon     NaN     1.8     3.3          0
#147  148   Dragonair   Dragon     NaN     4.0    16.5          0
#148  149   Dragonite   Dragon  Flying     2.2   210.0          0
#149  150      Mewtwo  Psychic     NaN     2.0   122.0          1
#
#[150 rows x 7 columns]
##print(df.to_string())# Выводит всё содержимое файла
'''

###Пятый степ(Selection)
'''
df = pd.read_csv("pokemons.csv", index_col = "Name")
##print(df["Name"])#Выводит не всю колонку только 5 начальных и 5 конечных значений
#-->
#<bound method Series.to_string of 0       Bulbasaur
#1         Ivysaur
#2        Venusaur
#3      Charmander
#          ...    
#145       Moltres
#146       Dratini
#147     Dragonair
#148     Dragonite
#149        Mewtwo
#Name: Name, Length: 150, dtype: str>
##print(df["Name"].to_string())# Выводит всю колонку
##print(df.loc[1])#Выборка по строке
##print(df)
#-->
#             No    Type1   Type2  Height  Weight  Legendary
#Name                                                       
#Bulbasaur     1    Grass  Poison     0.7     6.9          0
#Ivysaur       2    Grass  Poison     1.0    13.0          0
#Venusaur      3    Grass  Poison     2.0   100.0          0
#Charmander    4     Fire     NaN     0.6     8.5          0
#Charmeleon    5     Fire     NaN     1.1    19.0          0
#Moltres     146     Fire  Flying     2.0    60.0          1
#Dratini     147   Dragon     NaN     1.8     3.3          0
#Dragonair   148   Dragon     NaN     4.0    16.5          0
#Dragonite   149   Dragon  Flying     2.2   210.0          0
#Mewtwo      150  Psychic     NaN     2.0   122.0          1
#
#[150 rows x 6 columns]
##print(df.loc["Pikachu"])
#-->
#No                 25
#Type1        Electric
#Type2             NaN
#Height            0.4
#Weight            6.0
#Legendary           0
#Name: Pikachu, dtype: object
##print(df.loc["Charizard", ["Height", "Weight"]])# Колонки которые нас интересуют
#-->
#Height     1.7
#Weight    90.5
#Name: Charizard, dtype: float64
##print(df.loc["Charizard":"Blastoise", ["Height", "Weight"]])#Всё что между ними относительно веса и роста
#--> 
#           Height  Weight
#Name                     
#Charizard     1.7    90.5
#Squirtle      0.5     9.0
#Wartortle     1.0    22.5
#Blastoise     1.6    85.5
##print(df.iloc[0:11:2])#выбор по rows
#            No  Type1   Type2  Height  Weight  Legendary
#Name                                                    
#Bulbasaur    1  Grass  Poison     0.7     6.9          0
#Venusaur     3  Grass  Poison     2.0   100.0          0
#Charmeleon   5   Fire     NaN     1.1    19.0          0
#Squirtle     7  Water     NaN     0.5     9.0          0
#Blastoise    9  Water     NaN     1.6    85.5          0
#Metapod     11    Bug     NaN     0.7     9.9          0

##print(df.iloc[0:11:2, 0:3])
#-->
#            No  Type1   Type2
#Name                         
#Bulbasaur    1  Grass  Poison
#Venusaur     3  Grass  Poison
#Charmeleon   5   Fire     NaN
#Squirtle     7  Water     NaN
#Blastoise    9  Water     NaN
#Metapod     11    Bug     NaN


##pokemon = input("Enter a Pokemon name: ")

#try:
#    print(df.loc[pokemon])
#except KeyError:
#    print(f"{pokemon} not found")
#-->
#Enter a Pokemon name: Pikachu
#No                 25
#Type1        Electric
#Type2             NaN
#Height            0.4
#Weight            6.0
#Legendary           0
'''

###Шестой степ(filtering)
'''
df = pd.read_csv("pokemons.csv", index_col = "Name")

tall_pokemon = df[df["Height"] >= 2]#Выводит покемонов у которых достаточно большой рост >=2
##print(tall_pokemon)
#-->
#             No    Type1    Type2  Height  Weight  Legendary
#Name                                                        
#Venusaur      3    Grass   Poison     2.0   100.0          0
#Ekans        23   Poison      NaN     2.0     6.9          0
#Arbok        24   Poison      NaN     3.5    65.0          0
#Onix         95     Rock   Ground     8.8   210.0          0
#Exeggutor   103    Grass  Psychic     2.0   120.0          0
#Kangaskhan  115   Normal      NaN     2.2    80.0          0
#Gyarados    130    Water   Flying     6.5   235.0          0
#Lapras      131    Water      Ice     2.5   220.0          0
#Snorlax     143   Normal      NaN     2.1   460.0          0
#Moltres     146     Fire   Flying     2.0    60.0          1
#Dragonair   148   Dragon      NaN     4.0    16.5          0
#Dragonite   149   Dragon   Flying     2.2   210.0          0
#Mewtwo      150  Psychic      NaN     2.0   122.0          1




heavy_pokemon = df[df["Weight"] > 100]#Выводит покемонов у которых достаточно большой вес >100
##print(heavy_pokemon)
#-->
#            No     Type1    Type2  Height  Weight  Legendary
#Name                                                        
#Arcanine    59      Fire      NaN     1.9   155.0          0
#Machamp     68  Fighting      NaN     1.6   130.0          0
#Graveler    75      Rock   Ground     1.0   105.0          0
#Golem       76      Rock   Ground     1.4   300.0          0
#Dewgong     87     Water      Ice     1.7   120.0          0
#Cloyster    91     Water      Ice     1.5   132.5          0
#Onix        95      Rock   Ground     8.8   210.0          0
#Exeggutor  103     Grass  Psychic     2.0   120.0          0
#Rhyhorn    111    Ground     Rock     1.0   115.0          0
#Rhydon     112    Ground     Rock     1.9   120.0          0
#Gyarados   130     Water   Flying     6.5   235.0          0
#Lapras     131     Water      Ice     2.5   220.0          0
#Snorlax    143    Normal      NaN     2.1   460.0          0
#Dragonite  149    Dragon   Flying     2.2   210.0          0
#Mewtwo     150   Psychic      NaN     2.0   122.0          1



legendary_pokemon = df[df["Legendary"] == 1]# Выводит легендарных покемонов
##print(legendary_pokemon)
#-->
#           No     Type1   Type2  Height  Weight  Legendary
#Name                                                      
#Articuno  144       Ice  Flying     1.7    55.4          1
#Zapdos    145  Electric  Flying     1.6    52.6          1
#Moltres   146      Fire  Flying     2.0    60.0          1
#Mewtwo    150   Psychic     NaN     2.0   122.0          1


water_pokemon = df[(df["Type1"] == "Water")|(df["Type2"] == "Water")]#Выводит покемонов у которых один из типов вода
##print(water_pokemon)
#-->
#             No  Type1     Type2  Height  Weight  Legendary
#Name                                                       
#Squirtle      7  Water       NaN     0.5     9.0          0
#Wartortle     8  Water       NaN     1.0    22.5          0
#Blastoise     9  Water       NaN     1.6    85.5          0
#Psyduck      54  Water       NaN     0.8    19.6          0
#Golduck      55  Water       NaN     1.7    76.6          0
#Poliwag      60  Water       NaN     0.6    12.4          0
#Poliwhirl    61  Water       NaN     1.0    20.0          0
#Poliwrath    62  Water  Fighting     1.3    54.0          0
#Tentacool    72  Water    Poison     0.9    45.5          0
#Tentacruel   73  Water    Poison     1.6    55.0          0
#Slowpoke     79  Water   Psychic     1.2    36.0          0
#Slowbro      80  Water   Psychic     1.6    78.5          0
#Seel         86  Water       NaN     1.1    90.0          0
#Dewgong      87  Water       Ice     1.7   120.0          0
#Shellder     90  Water       NaN     0.3     4.0          0
#Cloyster     91  Water       Ice     1.5   132.5          0
#Krabby       98  Water       NaN     0.4     6.5          0
#Kingler      99  Water       NaN     1.3    60.0          0
#Horsea      116  Water       NaN     0.4     8.0          0
#Seadra      117  Water       NaN     1.2    25.0          0
#Goldeen     118  Water       NaN     0.6    15.0          0
#Seaking     119  Water       NaN     1.3    39.0          0
#Staryu      120  Water       NaN     0.8    34.5          0
#Starmie     121  Water   Psychic     1.1    80.0          0
#Magikarp    129  Water       NaN     0.9    10.0          0
#Gyarados    130  Water    Flying     6.5   235.0          0
#Lapras      131  Water       Ice     2.5   220.0          0
#Vaporeon    134  Water       NaN     1.0    29.0          0
#Omanyte     138   Rock     Water     0.4     7.5          0
#Omastar     139   Rock     Water     1.0    35.0          0
#Kabuto      140   Rock     Water     0.5    11.5          0
#Kabutops    141   Rock     Water     1.3    40.5          0




ff_pokemon = df[(df["Type1"] == "Fire")&(df["Type2"] == "Flying")]#Выводит покемонов у которых одновременно огненный и летающий тип
##print(ff_pokemon)
#-->
#            No Type1   Type2  Height  Weight  Legendary
#Name                                                   
#Charizard    6  Fire  Flying     1.7    90.5          0
#Moltres    146  Fire  Flying     2.0    60.0          1
'''


#Седьмой степ(Agregation)

'''
df = pd.read_csv("pokemons.csv")

##print(df.mean(numeric_only = True))
#-->
#No           75.500000
#Height        1.200000
#Weight       46.231333
#Legendary     0.026667
#dtype: float64


##print(df.sum(numeric_only = True))
#-->
#No           11325.0
#Height         180.0
#Weight        6934.7
#Legendary        4.0
#dtype: float64

##print(df.min(numeric_only = True))
#-->
#No           1.0
#Height       0.2
#Weight       0.1
#Legendary    0.0
#dtype: float64
##print(df.max(numeric_only = True))
#-->
#No           150.0
#Height         8.8
#Weight       460.0
#Legendary      1.0
#dtype: float64
##print(df.count())
#-->
#No           150
#Name         150
#Type1        150
#Type2         67
#Height       150
#Weight       150
#Legendary    150
#dtype: int64


##print(df["Height"].mean(numeric_only = True))#--> 1.2
##print(df["Height"].sum(numeric_only = True))#--> 180.0
##print(df["Height"].min(numeric_only = True))#--> 0.2
##rint(df["Height"].max(numeric_only = True))#--> 8.8
##print(df["Height"].count())#--> 150


group = df.groupby("Type1")# Объект Series из дата фрейма где "Type1" это индекс для какой-то колонки

##print(group["Height"].mean())
#-->
#Type1
#Bug         0.900000
#Dragon      2.666667
#Electric    0.855556
#Fairy       0.950000
#Fighting    1.185714
print(group["Height"].sum())
#-->
#Type1
#Bug         10.8
#Dragon       8.0
#Electric     7.7
#Fairy        1.9
#Fighting     8.3
#Fire        14.6
#Ghost        4.4
#Grass       13.0
#Ground       6.8
#Ice          3.1
#Normal      21.7
#Poison      17.1
#Psychic      9.6
#Rock        16.6
#Water       36.4
#Name: Height, dtype: float64

##print(group["Height"].min())
#-->
#Type1
#Bug         0.3
#Dragon      1.8
#Electric    0.3
#Fairy       0.6
#Fighting    0.5
#Fire        0.6
#Ghost       1.3
#Grass       0.4
#Ground      0.2
#Ice         1.4
#Normal      0.3
#Poison      0.4
#Psychic     0.9
#Rock        0.4
#Water       0.3
#Name: Height, dtype: float64

##print(group["Height"].max())
#-->
#Type1
#Bug         1.5
#Dragon      4.0
#Electric    1.6
#Fairy       1.3
#Fighting    1.6
#Fire        2.0
#Ghost       1.6
#Grass       2.0
#Ground      1.9
#Ice         1.7
#Normal      2.2
#Poison      3.5
#Psychic     2.0
#Rock        8.8
#Water       6.5
#Name: Height, dtype: float64


##print(group["Height"].count())
#-->
#Type1
#Bug         12
#Dragon       3
#Electric     9
#Fairy        2
#Fighting     7
#Fire        12
#Ghost        3
#Grass       12
#Ground       8
#Ice          2
#Normal      22
#Poison      14
#Psychic      7
#Rock         9
#Water       28
#Name: Height, dtype: int64
'''

#Восьмой степ(Очистка данных)


df = pd.read_csv("pokemons.csv", index_col="Name")


####df = df.drop(columns = ["Legendary", "No"])# удаляем колонки по именам
##print(df)
#-->
#              Type1   Type2  Height  Weight
#Name                                       
#Bulbasaur     Grass  Poison     0.7     6.9
#Ivysaur       Grass  Poison     1.0    13.0
#Venusaur      Grass  Poison     2.0   100.0
#Charmander     Fire     NaN     0.6     8.5
#Charmeleon     Fire     NaN     1.1    19.0
#...             ...     ...     ...     ...
#Moltres        Fire  Flying     2.0    60.0
#Dratini      Dragon     NaN     1.8     3.3
#Dragonair    Dragon     NaN     4.0    16.5
#Dragonite    Dragon  Flying     2.2   210.0
#Mewtwo      Psychic     NaN     2.0   122.0



####df = df.dropna(subset=["Type2"])#Везде где Nan удаляем

##print(df.to_string())

####df = df.fillna({"Type2": "None"})#Везде где Nan заменяем
##print(df)
#-->
#             No    Type1   Type2  Height  Weight  Legendary
#Name                                                       
#Bulbasaur     1    Grass  Poison     0.7     6.9          0
#Ivysaur       2    Grass  Poison     1.0    13.0          0
#Venusaur      3    Grass  Poison     2.0   100.0          0
#Charmander    4     Fire    None     0.6     8.5          0
#Charmeleon    5     Fire    None     1.1    19.0          0
#...         ...      ...     ...     ...     ...        ...
#Moltres     146     Fire  Flying     2.0    60.0          1
#Dratini     147   Dragon    None     1.8     3.3          0
#Dragonair   148   Dragon    None     4.0    16.5          0
#Dragonite   149   Dragon  Flying     2.2   210.0          0
#Mewtwo      150  Psychic    None     2.0   122.0          1
#
#[150 rows x 6 columns]

####df["Type1"] = df["Type1"].replace({"Grass": "GRASS"})#Замена значения
##print(df)
#-->
#             No    Type1   Type2  Height  Weight  Legendary
#Name                                                       
#Bulbasaur     1    GRASS  Poison     0.7     6.9          0
#Ivysaur       2    GRASS  Poison     1.0    13.0          0
#Venusaur      3    GRASS  Poison     2.0   100.0          0
#Charmander    4     Fire     NaN     0.6     8.5          0
#Charmeleon    5     Fire     NaN     1.1    19.0          0
#...         ...      ...     ...     ...     ...        ...
#Moltres     146     Fire  Flying     2.0    60.0          1
#Dratini     147   Dragon     NaN     1.8     3.3          0
#Dragonair   148   Dragon     NaN     4.0    16.5          0
#Dragonite   149   Dragon  Flying     2.2   210.0          0
#Mewtwo      150  Psychic     NaN     2.0   122.0          1


####df["Type1"] = df["Type1"].str.lower()#Стандартизация текста
##print(df)
#-->
#             No    Type1   Type2  Height  Weight  Legendary
#Name                                                       
#Bulbasaur     1    grass  Poison     0.7     6.9          0
#Ivysaur       2    grass  Poison     1.0    13.0          0
#Venusaur      3    grass  Poison     2.0   100.0          0
#Charmander    4     fire     NaN     0.6     8.5          0
#Charmeleon    5     fire     NaN     1.1    19.0          0
#...         ...      ...     ...     ...     ...        ...
#Moltres     146     fire  Flying     2.0    60.0          1
#Dratini     147   dragon     NaN     1.8     3.3          0
#Dragonair   148   dragon     NaN     4.0    16.5          0
#Dragonite   149   dragon  Flying     2.2   210.0          0
#Mewtwo      150  psychic     NaN     2.0   122.0          1
#
#[150 rows x 6 columns]



####df["Legendary"] = df["Legendary"].astype(bool)# fix data types

##print(df)
#-->
#             No    Type1   Type2  Height  Weight  Legendary
#Name                                                       
#Bulbasaur     1    Grass  Poison     0.7     6.9      False
#Ivysaur       2    Grass  Poison     1.0    13.0      False
#Venusaur      3    Grass  Poison     2.0   100.0      False
#Charmander    4     Fire     NaN     0.6     8.5      False
#Charmeleon    5     Fire     NaN     1.1    19.0      False
#...         ...      ...     ...     ...     ...        ...
#Moltres     146     Fire  Flying     2.0    60.0       True
#Dratini     147   Dragon     NaN     1.8     3.3      False
#Dragonair   148   Dragon     NaN     4.0    16.5      False
#Dragonite   149   Dragon  Flying     2.2   210.0      False
#Mewtwo      150  Psychic     NaN     2.0   122.0       True
#
#[150 rows x 6 columns]

####df = df.drop_duplicates()
##print(df)
#-->
#             No    Type1   Type2  Height  Weight  Legendary
#Name                                                       
#Bulbasaur     1    Grass  Poison     0.7     6.9          0
#Ivysaur       2    Grass  Poison     1.0    13.0          0
#Venusaur      3    Grass  Poison     2.0   100.0          0
#Charmander    4     Fire     NaN     0.6     8.5          0
#Charmeleon    5     Fire     NaN     1.1    19.0          0
#...         ...      ...     ...     ...     ...        ...
#Moltres     146     Fire  Flying     2.0    60.0          1
#Dratini     147   Dragon     NaN     1.8     3.3          0
#Dragonair   148   Dragon     NaN     4.0    16.5          0
#Dragonite   149   Dragon  Flying     2.2   210.0          0
#Mewtwo      150  Psychic     NaN     2.0   122.0          1
#
#[150 rows x 6 columns]
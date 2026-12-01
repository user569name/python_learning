import pandas as pd
#Selection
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
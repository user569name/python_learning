import pandas as pd
#Очистка данных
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
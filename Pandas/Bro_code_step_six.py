import pandas as pd
#filtering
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
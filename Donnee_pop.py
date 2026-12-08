import csv

# IMPORTATION DES DONNEES D'UN FICHIER CSV : 2008

donnees_2008 = []

csvpop2008 = open(r".\SAE 105\TD1\donnees_2008.csv", )

for row in csvpop2008 :
    donnees_2008.append(row.strip().split(','))

donnees_2008 = [[donnees_2008[i+1][0],donnees_2008[i+1][2], donnees_2008[i+1][5],int(donnees_2008[i+1][7]),int(donnees_2008[i+1][9])] for i in range(len(donnees_2008) - 1)]


#print(len(donnees_2008))

# IMPORTATION DES DONNEES D'UN FICHIER CSV : 2016

donnees_2016 = []

csvpop2016 = open(r".\SAE 105\TD1\donnees_2016.csv", )

for row in csvpop2016 :
    donnees_2016.append(row.strip().split(','))

donnees_2016 = [[donnees_2016[i+1][0],donnees_2016[i+1][2],donnees_2016[i+1][5],int(donnees_2016[i+1][7]),int(donnees_2016[i+1][9])] for i in range(len(donnees_2016) - 1)]

#print(len(donnees_2016))

# IMPORTATION DES DONNEES D'UN FICHIER CSV : 2021

donnees_2021 = []

csvpop2021 = open(r"C:\Users\Davy\Documents\Cours\SAE 105\TD1\donnees_2021.csv", )

for row in csvpop2021 :
    donnees_2021.append(row.strip().split(';'))

donnees_2021 = [[donnees_2021[i+1][0],donnees_2021[i+1][1],donnees_2021[i+1][2],int(donnees_2021[i+1][3]),int(donnees_2021[i+1][5])] for i in range(len(donnees_2021) - 1)]

#print(len(donnees_2021))

# IMPORTATION DES DONNEES D'UN FICHIER CSV : 2023

donnees_2023 = []

csvpop2023 = open(r"C:\Users\Davy\Documents\Cours\SAE 105\TD1\donnees_2023.csv", )

for row in csvpop2023 :
    donnees_2023.append(row.strip().split(';'))

donnees_2023 = [[donnees_2023[i+1][0],donnees_2023[i+1][2],donnees_2023[i+1][6],int(donnees_2023[i+1][8]),int(donnees_2023[i+1][10])] for i in range(len(donnees_2023) - 1)]

#print(len(donnees_2023))


print(donnees_2008[0])
print(donnees_2016[0])
print(donnees_2021[0])
print(donnees_2023[0])

# VARIABLE CONTENANT LES CLES POUR TROUVER LA COMMUNE DE SENAN

identifiant = ()




# RECOLTE DES DONNEES DE SENAN POUR CHAQUE ANNEES

Senan_popmun = {}
Senan_poptot = {}

for i in range(len(donnees_2008)):
    if donnees_2008[i][2] == "384" and donnees_2008[i][1] == "89":
        Senan_popmun["2008"]=donnees_2008[i][3]
        Senan_poptot["2008"]=donnees_2008[i][4]
for i in range(len(donnees_2016)):
    if donnees_2016[i][2] == 384 and donnees_2016[i][1] == 89:
        Senan_popmun["2016"] = donnees_2016[i][3]
        Senan_poptot["2016"] = donnees_2016[i][4]
for i in range(len(donnees_2021)):
    if donnees_2021[i][2] == 89384 and donnees_2021[i][1] == 89:
        Senan_popmun["2021"] = donnees_2021[i][3]
        Senan_poptot["2021"] = donnees_2021[i][4]
for i in range(len(donnees_2023)):
    if donnees_2023[i][2] == 89384 and donnees_2023[i][1] == 89:
        Senan_popmun["2023"] = donnees_2023[i][3]
        Senan_poptot["2023"] = donnees_2023[i][4]


print(Senan_popmun)
print(Senan_poptot)




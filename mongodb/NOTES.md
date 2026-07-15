# Guide CLI de MongoDB

## Introduction
MongoDB fournit une interface en ligne de commande (CLI) puissante pour interagir avec la base de données. Ce guide vous aidera à comprendre et à utiliser efficacement la CLI de MongoDB.

## 1. Démarrage et Arrêt de MongoDB

### Démarrer le Service MongoDB
```sh
sudo systemctl start mongod   # Pour les distributions Linux basées sur systemd
sudo service mongod start     # Pour les distributions Linux basées sur sysvinit
```

### Arrêter le Service MongoDB
```sh
sudo systemctl stop mongod
sudo service mongod stop
```

### Redémarrer MongoDB
```sh
sudo systemctl restart mongod
```

### Vérifier l'État de MongoDB
```sh
sudo systemctl status mongod
```

## 2. Connexion au Shell MongoDB
```sh
mongosh -u datascientest -p dst123   # Se connecter au shell MongoDB
```

## 3. Opérations sur les Bases de Données

### Afficher les Bases de Données
```sh
show dbs
```

### Changer ou Créer une Base de Données
```sh
use <nom_base_de_donnees>
```

### Afficher la Base Actuelle
```sh
db
```

### Supprimer une Base de Données
```sh
db.dropDatabase()
```

## 4. Opérations sur les Collections

### Afficher les Collections
```sh
show collections
```

### Créer une Collection
```sh
db.createCollection("nom_collection")
```

### Supprimer une Collection
```sh
db.nom_collection.drop()
```

## 5. Requêter MongoDB via Python

MongoDB peut être interrogé via Python en utilisant la bibliothèque `pymongo`.

### a) Connexion avec MongoClient

Installation de pymongo :
```sh
pip3 install pymongo
```

Connexion à MongoDB :
```python
from pymongo import MongoClient

client = MongoClient(
    host="127.0.0.1",
    port=27017,
    username="datascientest",
    password="dst123"
)

print(client.list_database_names())
```

### b) Sélection et Manipulation des Données

#### Sélectionner une base de données et une collection :
```python
sample = client["sample"]
c_zips = sample["zips"]
print(c_zips.find_one())
```

#### Insérer des documents :
```python
data = [
  {"name": "Melthouse","bread":"Wheat","sauce": "Ceasar"},
  {"name": "Italian BMT", "extras": ["pickles","onions","lettuce"],"sauce":["Chipotle", "Aioli"]},
  {"name": "Steakhouse Melt","bread":"Parmesan Oregano"}, 
  {"name": "Germinal", "author":"Emile Zola"}, 
  {"pastry":"cream puff","flavour":"chocolate","size":"big"}
]

rand = sample.create_collection(name="rand")
rand.insert_many(data)
```

#### Rechercher des données :
```python
for i in c_zips.find({}, {"_id": 0, "city": 1}):
    print(i)
```

#### Filtrer avec des expressions régulières :
```python
import re 
exp = re.compile("^[0-9]*$")
print(list(c_zips.find({"city": exp}, {"city": 1})))
```

### c) Agrégations et Analyses Avancées

#### Exemple : Trouver la société qui a acquis Tumblr
```python
from pprint import pprint
pprint(
    list(
        client["sample"]["cie"].aggregate(
            [
                {"$match": {"acquisitions.company.name": "Tumblr"}},
                {"$project": {"_id": 1, "society": "$name"}}
            ]
        )
    )
)
```

#### Exemple : Compter les documents selon une valeur de champ
```python
col = client["sample"]["weather"]
for i in col.aggregate([{"$group": {"_id": "$weather.main", "nb": {"$sum": 1}}}]):
    print(i)
```

### d) Collecte et Stockage de Données via API

#### Récupérer les données météorologiques et les stocker :
```python
import os, requests
from datetime import datetime

KEY = os.getenv("WEATHER")
CITY = "COURBEVOIE"

r = requests.get(
    url=f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={KEY}"
)
data = r.json()

clean_data = {i: data[i] for i in ["weather", "main"]}
clean_data["weather"] = clean_data["weather"][0]
clean_data["time"] = datetime.now().strftime("%H:%M:%S")
clean_data["city"] = CITY

col.insert_one(clean_data)
```

#### Récupérer des données pour plusieurs villes :
```python
def add_data(client, cities):
    col = client["sample"]["weather"]
    for city in cities:
        r = requests.get(
            url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={KEY}"
        )
        data = r.json()
        clean_data = {i: data[i] for i in ["weather", "main"]}
        clean_data["weather"] = clean_data["weather"][0]
        clean_data["time"] = datetime.now().strftime("%H:%M:%S")
        clean_data["city"] = city
        col.insert_one(clean_data)

add_data(client, ["courbevoie", "puteaux", "lourdes", "bourg-la-reine"])
```

#### Compter les documents selon des conditions :
```python
print(col.count_documents({"main.temp_min": {"$gte": 287}, "main.temp_max": {"$lte": 291}}))
```

## Conclusion
Ce guide fournit une référence rapide et avancée pour utiliser MongoDB en CLI et via Python. Comprendre ces commandes vous aidera à interagir et gérer efficacement vos bases de données MongoDB.


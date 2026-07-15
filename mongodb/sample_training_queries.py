from pymongo import MongoClient
from pprint import pprint

# Connexion avec authentification
client = MongoClient(
    host="127.0.0.1",
    port=27017,
    username="datascientest",  # auth line 1
    password="dst123"   # auth line 2
)

# (b) Afficher la liste des bases de données
print("------- (b) Databases:", client.list_database_names())

# (c) Sélectionner la base 'sample' et afficher ses collections
db = client["sample"]
print("------- (c) Collections in 'sample':", db.list_collection_names())

# (d) Afficher un document de la collection books
book = db.books.find_one()
print("------- (d) Un document dans 'books':")
pprint(book)

# (e) Afficher le nombre de documents dans la collection books
count = db.books.count_documents({})
print("------- (e) Nombre de documents dans books:", count)

# --- Exploration de la base ---

# (a) Nombre de livres avec > 400 pages et ceux publiés
count_400 = db.books.count_documents({"pageCount": {"$gt": 400}})
count_400_published = db.books.count_documents({"pageCount": {"$gt": 400}, "status": "PUBLISH"})
print("------- (a) Livres avec > 400 pages:", count_400)
print("------- (a) Livres avec > 400 pages et status PUBLISH:", count_400_published)

# (b) Nombre de livres ayant 'Android' dans shortDescription ou longDescription
query_android = {
    "$or": [
        {"shortDescription": {"$regex": "Android", "$options": "i"}},
        {"longDescription": {"$regex": "Android", "$options": "i"}}
    ]
}
count_android = db.books.count_documents(query_android)
print("------- (b) Livres avec 'Android' dans la description:", count_android)

# (c) Regrouper les documents pour extraire les catégories (index 0 et 1)
pipeline_categories = [
    {
        "$group": {
            "_id": None,
            "cat0": {"$addToSet": {"$arrayElemAt": ["$categories", 0]}},
            "cat1": {"$addToSet": {"$arrayElemAt": ["$categories", 1]}}
        }
    }
]
print("------- (c) Groupage des catégories:")
pprint(list(db.books.aggregate(pipeline_categories)))

# (d) Nombre de livres mentionnant Python, Java, C++ ou Scala dans longDescription
query_lang = {
    "longDescription": {
        "$regex": "(Python|Java|C\\+\\+|Scala)",
        "$options": "i"
    }
}
count_lang = db.books.count_documents(query_lang)
print("------- (d) Livres mentionnant Python, Java, C++ ou Scala:", count_lang)

# (e) Statistiques: nombre maximal, minimal et moyen de pageCount par catégorie
pipeline_stats = [
    {"$unwind": "$categories"},
    {
        "$group": {
            "_id": "$categories",
            "maxPages": {"$max": "$pageCount"},
            "minPages": {"$min": "$pageCount"},
            "avgPages": {"$avg": "$pageCount"}
        }
    }
]
print("------- (e) Statistiques de pages par catégorie:")
pprint(list(db.books.aggregate(pipeline_stats)))

# (f) Extraire année, mois et jour de publishedDate pour les livres publiés après 2009 (limite 20)
pipeline_date = [
    {
        "$project": {
            "year": {"$year": "$publishedDate"},
            "month": {"$month": "$publishedDate"},
            "day": {"$dayOfMonth": "$publishedDate"},
            "title": 1
        }
    },
    {"$match": {"year": {"$gt": 2009}}},
    {"$limit": 20}
]
print("------- (f) Projection de la date (livres publiés après 2009):")
pprint(list(db.books.aggregate(pipeline_date)))

# (g) Créer de nouveaux attributs à partir de la liste authors (affichage des 20 premiers par date de publication)
pipeline_authors = [
    {
        "$project": {
            "author_1": {"$arrayElemAt": ["$authors", 0]},
            "author_2": {"$arrayElemAt": ["$authors", 1]},
            "author_3": {"$arrayElemAt": ["$authors", 2]},
            "title": 1,
            "publishedDate": 1
        }
    },
    {"$sort": {"publishedDate": 1}},
    {"$limit": 20}
]
print("------- (g) Projection des auteurs (20 premiers):")
pprint(list(db.books.aggregate(pipeline_authors)))

# (h) Comptage des publications par premier auteur (top 10)
pipeline_first_author = [
    {
        "$project": {
            "first_author": {"$arrayElemAt": ["$authors", 0]}
        }
    },
    {
        "$group": {
            "_id": "$first_author",
            "count": {"$sum": 1}
        }
    },
    {"$sort": {"count": -1}},
    {"$limit": 10}
]
print("------- (h) Top 10 des premiers auteurs par publications:")
pprint(list(db.books.aggregate(pipeline_first_author)))

# (i) [OPTIONNEL] Distribution du nombre d'auteurs par document
pipeline_author_count = [
    {
        "$project": {
            "numAuthors": {"$size": "$authors"}
        }
    },
    {
        "$group": {
            "_id": "$numAuthors",
            "count": {"$sum": 1}
        }
    }
]
print("------- (i) Distribution du nombre d'auteurs par document:")
pprint(list(db.books.aggregate(pipeline_author_count)))

# (j) [OPTIONNEL] Occurrence de chaque auteur selon son index (limité à 20)
pipeline_author_index = [
    {"$unwind": {"path": "$authors", "includeArrayIndex": "index"}},
    {"$match": {"authors": {"$ne": ""}}},
    {
        "$group": {
            "_id": "$index",
            "occurrence": {"$sum": 1}
        }
    },
    {"$sort": {"occurrence": -1}},
    {"$limit": 20}
]
print("------- (j) Occurrence des auteurs par position:")
pprint(list(db.books.aggregate(pipeline_author_index)))

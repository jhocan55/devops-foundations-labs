from pymongo import MongoClient
from pprint import pprint
import re

client = MongoClient(
    host = "127.0.0.1",
    port = 27017,
    username = "datascientest",
    password = "dst123"
)

print(client.list_database_names())
db = client["sample"]
print(db.list_collection_names())

db_dictionary = client["sample"]["zips"]    
print(db_dictionary.find_one())

c_zips = db["zips"]
print(c_zips.find_one())

# rand = db.create_collection(name="rand")
rand = db["rand"]

# We can check the creation of the collection with this 
print(db.list_collection_names())

data = [
  {"name": "Melthouse","bread":"Wheat","sauce": "Ceasar"},
  {"name": "Italian BMT", "extras": ["pickles","onions","lettuce"],"sauce":["Chipotle", "Aioli"]},
  {"name": "Steakhouse Melt","bread":"Parmesan Oregano"}, 
  {"name": "Germinal", "author":"Emile Zola"}, 
  {"pastry":"cream puff","flavour":"chocolate","size":"big"}
]

rand.insert_many(data)

zips = client["sample"]["zips"]

for i in list(zips.find({},{"_id":0,"city":1})):
    print(i)

print(zips.find().distinct("state"))

pprint(client["sample"]["cie"].find_one())

exp = re.compile("^[0-9]*$")
pprint(list(zips.find({"city": exp}, {"city": 1})))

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
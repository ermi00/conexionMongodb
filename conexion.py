from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["demo_db"]
coll = db["usuarios"]

coll.insert_one({"nombre": "miguel", "email": "miguel@example.com"})
print(coll.find_one({"nombre": "miguel"}))
import json
from pymongo import MongoClient

def import_json_lines(file_path, db_name="tourisme_paris", collection_name="lieux"):
    client = MongoClient("mongodb://localhost:27017/")
    db = client[db_name]
    collection = db[collection_name]

    inserted_count = 0
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            try:
                doc = json.loads(line)
                collection.insert_one(doc)
                inserted_count += 1
            except Exception as e:
                print(f"Erreur sur une ligne : {e}")
    print(f"{inserted_count} documents insérés.")

if __name__ == "__main__":
    import_json_lines("tourPedia_paris.json")

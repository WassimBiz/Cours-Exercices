from pymongo import MongoClient
import json
import re
from datetime import datetime
import pandas as pd
from exporter import export_to_json, export_to_excel

def connect_to_mongodb():
    """Établir une connexion à MongoDB et créer la collection si nécessaire"""
    try:
        client = MongoClient('mongodb://localhost:27017/')
        db = client['tourisme_paris']
        
        # Créer la collection si elle n'existe pas
        collection = db['lieux']
        
        # Créer l'index géospatial si il n'existe pas
        try:
            collection.create_index([("location.geo", "2dsphere")])
            print("Index géospatial créé avec succès")
        except Exception as e:
            print(f"Erreur lors de la création de l'index géospatial: {e}")
            
        return client, collection
    except Exception as e:
        print(f"Erreur de connexion: {e}")
        return None, None

def process_documents(collection):
    """Traiter tous les documents et extraire les codes postaux"""
    try:
        # Vérifier si la collection est vide
        total_docs = collection.count_documents({})
        if total_docs == 0:
            print("La collection est vide. Veuillez importer les données.")
            return 0, total_docs
            
        processed_count = 0
        for doc in collection.find():
            address = doc.get('address')
            if address:
                # Extraire le code postal
                zipcode = extract_zipcode(address)
                
                # Normaliser l'adresse
                normalized_addr = normalize_address(address)
                
                # Mettre à jour le document
                update_data = {}
                if zipcode:
                    update_data['zipcode'] = zipcode
                    # Supprimer le code postal de l'adresse originale
                    cleaned_address = re.sub(r'\b\d{5}\b', '', address).strip()
                    update_data['address'] = cleaned_address
                
                if update_data:
                    collection.update_one(
                        {'_id': doc['_id']},
                        {'$set': update_data}
                    )
                    processed_count += 1
                    
        return processed_count, total_docs
    except Exception as e:
        print(f"Erreur lors du traitement des documents: {e}")
        return 0, 0

def extract_zipcode(address):
    """Extraire le code postal de l'adresse"""
    pattern = r'\b(\d{5})\b'
    match = re.search(pattern, address)
    return match.group(0) if match else None

def normalize_address(address):
    """Normaliser le format d'adresse"""
    patterns = {
        r'SQ DE ': 'Square de ',
        r'SQ ': 'Square ',
        r'BVD ': 'Boulevard ',
        r'RUE ': 'Rue '
    }
    
    normalized = address.upper()
    for pattern, replacement in patterns.items():
        normalized = re.sub(pattern, replacement, normalized)
    return normalized

def process_documents(collection):
    """Traiter tous les documents et extraire les codes postaux"""
    processed_count = 0
    total_docs = collection.count_documents({})
    
    for doc in collection.find():
        address = doc.get('address')
        if address:
            # Extraire le code postal
            zipcode = extract_zipcode(address)
            
            # Normaliser l'adresse
            normalized_addr = normalize_address(address)
            
            # Mettre à jour le document
            update_data = {}
            if zipcode:
                update_data['zipcode'] = zipcode
                # Supprimer le code postal de l'adresse originale
                cleaned_address = re.sub(r'\b\d{5}\b', '', address).strip()
                update_data['address'] = cleaned_address
            
            if update_data:
                collection.update_one(
                    {'_id': doc['_id']},
                    {'$set': update_data}
                )
                processed_count += 1
                
    return processed_count, total_docs

def get_restaurants_near_notredame(collection):
    """Obtenir les restaurants près de Notre-Dame"""
    # Coordonnées approximatives de Notre-Dame
    center_lat = 48.8566
    center_lon = 2.3522
    max_distance = 2000  # 2km en mètres
    
    pipeline = [
        {"$geoNear": {
            "near": {
                "type": "Point",
                "coordinates": [center_lon, center_lat]
            },
            "distanceField": "distance",
            "maxDistance": max_distance,
            "spherical": True
        }},
        {"$project": {
            "_id": 0,
            "nom": "$name",
            "adresse": "$address",
            "code_postal": "$zipcode"
        }}
    ]
    
    return list(collection.aggregate(pipeline))

def main():
    # Connexion à MongoDB
    client, collection = connect_to_mongodb()
    if collection is None:
        return

    # Traiter les documents
    processed, total = process_documents(collection)
    print(f"Documents traités: {processed}/{total}")

    # Obtenir les restaurants près de Notre-Dame
    restaurants = get_restaurants_near_notredame(collection)
    print("Nombre de restaurants trouvés :", len(restaurants))

    if restaurants:
        print("Premier exemple :", restaurants[0])

        # Créer les fichiers de sortie
        from exporter import export_to_json, export_to_excel
        export_to_json(restaurants)
        export_to_excel(restaurants)
    else:
        print("Aucun restaurant trouvé autour de Notre-Dame.")

    # Fermer la connexion
    client.close()

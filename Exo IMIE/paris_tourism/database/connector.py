from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

class MongoDBManager:
    def __init__(self, uri="mongodb://localhost:27017/", timeout=5000):
        self.uri = uri
        self.timeout = timeout
        self._client = None

    @property
    def client(self):
        if not self._client:
            try:
                self._client = MongoClient(self.uri, serverSelectionTimeoutMS=self.timeout)
                self._client.admin.command('ping')
            except ConnectionFailure as e:
                raise ConnectionError(f"Échec de connexion à MongoDB: {e}")
        return self._client

    def get_database(self, db_name):
        return self.client[db_name]

    def get_collection(self, db_name, col_name):
        return self.get_database(db_name)[col_name]
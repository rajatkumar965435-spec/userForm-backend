from pymongo import MongoClient
from pymongo.collection import Collection
from pymongo.errors import PyMongoError

from app.config.settings import settings

if not settings.mongo_uri:
    raise RuntimeError("MONGO_URL must be configured")

client = MongoClient(settings.mongo_uri, serverSelectionTimeoutMS=5000)
db = client[settings.db_name]

users_collection = db["users"]


def initialize_database() -> None:
    try:
        users_collection.create_index("email", unique=True)
    except PyMongoError as exc:
        raise RuntimeError("Could not initialize MongoDB indexes") from exc


def get_users_collection() -> Collection:
    return users_collection


def close_mongo_client() -> None:
    client.close()
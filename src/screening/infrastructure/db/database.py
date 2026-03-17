from beanie import init_beanie
from pymongo import AsyncMongoClient

from src.screening.infrastructure.config import settings
from src.screening.infrastructure.db.shemas import ScreeningSchema

async def init_mongo():
    client = AsyncMongoClient(settings.mongo.async_url)
    db = client.screening_service_db
    
    await init_beanie(
        database = db,
        document_models=[
            ScreeningSchema
        ]
    )
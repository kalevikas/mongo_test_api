from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from pymongo import MongoClient
from bson import ObjectId
import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
load_dotenv()

app = FastAPI()

mongo_url = os.getenv("mongo_url")
client = AsyncIOMotorClient(mongo_url)
db = client["testdatabase"]
collection = db["test_collection"]

class Testdata(BaseModel):
    name: str
    phone: int
    city: str
    cource: str

@app.post("/insert_data")
async def test_data_insert(data: Testdata):
    result = await collection.insert_one(data.dict())
    return str(result.inserted_id)

@app.get("/get_data")
async def get_data():
    items = []
    cursor = collection.find({})
    async for document in cursor:
        document["_id"] = str(document["_id"])
        items.append(document)
    return items
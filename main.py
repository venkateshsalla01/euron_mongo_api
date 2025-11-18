from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
Client = AsyncIOMotorClient(MONGO_URL)
db = Client["euron"]
euron_data = db["euron_coll"]

app = FastAPI()

class eurondata(BaseModel):
    name:str
    phone:int
    city:str
    course: str

@app.post("/euron/insert")
async def euron_data_insert_helper(data:eurondata):
    result  = await euron_data.insert_one(data.dict())
    return str(result.inserted_id)

@app.get("/getData")
async def get_euron_data():
    items = []
    cursor = euron_data.find({})  
    async for document in cursor:
        document["_id"] = str(document["_id"])
        items.append(document)

    return items
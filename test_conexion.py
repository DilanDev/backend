import asyncio
import motor.motor_asyncio
from dotenv import load_dotenv
import os

load_dotenv()

async def test():
    client = motor.motor_asyncio.AsyncIOMotorClient(os.getenv("MONGO_URL"))
    db = client[os.getenv("DB_NAME") or ""]
    
    # Inserta un documento de prueba
    resultado = await db["estudiantes"].insert_one({"nombre": "Test", "codigo": "000"})
    print("✅ Conexión exitosa. ID insertado:", resultado.inserted_id)
    
    # Borra el documento de prueba
    await db["estudiantes"].delete_one({"_id": resultado.inserted_id})
    print("✅ Documento de prueba eliminado")

asyncio.run(test())
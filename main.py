import asyncio
from config import GeminiSettings
from database.database import db

settings = GeminiSettings()
client = settings.CLIENT


async def startup():
    """Initialise les ressources au démarrage"""
    try:
        await db.connect()
        print("✅ Database connected successfully.")
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        raise


async def shutdown():
    """Ferme les ressources à l'arrêt"""
    try:
        await db.disconnect()
        print("✅ Database disconnected.")
    except Exception as e:
        print(f"❌ Error during shutdown: {e}")


if __name__ == "__main__":
    if client:
        print("✅ Google GenAI Client initialized successfully.")

    # Si tu utilises FastAPI / Starlette
    # Les events sont gérés automatiquement

    # Si tu lances juste du code Python :
    asyncio.run(startup())
    try:
        # Ton code ici
        print("App running...")
    finally:
        asyncio.run(shutdown())

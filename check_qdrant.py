import os
import asyncio
from qdrant_client import AsyncQdrantClient
from dotenv import load_dotenv, find_dotenv

async def list_collections():
    load_dotenv(find_dotenv())
    
    url = os.getenv("QDRANT_URL")
    api_key = os.getenv("QDRANT_API_KEY")
    
    print(f"Connecting to: {url}")
    
    client = AsyncQdrantClient(url=url, api_key=api_key)
    
    try:
        collections = await client.get_collections()
        print("\n--- Available Collections ---")
        for c in collections.collections:
            print(f"- {c.name}")
        print("-----------------------------\n")
    except Exception as e:
        print(f"Error listing collections: {e}")
    finally:
        await client.close()

if __name__ == "__main__":
    asyncio.run(list_collections())

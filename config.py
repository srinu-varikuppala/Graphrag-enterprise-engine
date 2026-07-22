# config.py

NEO4J_URI = "bolt://localhost:7687"

NEO4J_USERNAME = "neo4j"

NEO4J_PASSWORD = "graphrag@123"


from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

CHROMA_DB_PATH = BASE_DIR / "chroma_db"
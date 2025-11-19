import os

# Configuration
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
EMBEDDING_MODEL = "models/text-embedding-004"
GENERATION_MODEL = "gemini-1.5-flash"
MAX_CHUNK_SIZE = 1000  # Reduced for serverless
CHUNK_OVERLAP = 100
TOP_K_RETRIEVAL = 5
TEMPERATURE = 0.2

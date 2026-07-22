from pathlib import Path

from ingestion.loader import load_documents
from data.preprocessing.cleaner import clean_documents
from chunking.chunker import create_chunks

from embedding.embedder import generate_embeddings
from vector_store.chroma_store import store_embeddings

from graph.entity_extractor import extract_entities
from graph.relation_extractor import extract_relations
from graph.graph_builder import KnowledgeGraphBuilder
from graph.neo4j_manager import Neo4jManager
from graph.community_detection import CommunityDetector
from graph.summarizer import CommunitySummarizer


# ======================================================
# Paths
# ======================================================

BASE_DIR = Path(__file__).resolve().parent
PDF_FOLDER = BASE_DIR / "data" / "raw"

# ======================================================
# 1. Load Documents
# ======================================================

print("=" * 60)
print("STEP 1 : Loading PDFs")
print("=" * 60)

documents = load_documents(PDF_FOLDER)
print(f"Loaded {len(documents)} pages")

# ======================================================
# 2. Clean Documents
# ======================================================

print("\nSTEP 2 : Cleaning Documents")

cleaned_documents = clean_documents(documents)

# ======================================================
# 3. Chunking
# ======================================================

print("\nSTEP 3 : Creating Chunks")

chunks = create_chunks(cleaned_documents)

print(f"Chunks Created : {len(chunks)}")

# ======================================================
# 4. Embeddings
# ======================================================

print("\nSTEP 4 : Generating Embeddings")

embedded_chunks = generate_embeddings(chunks)

# ======================================================
# 5. Store in Chroma
# ======================================================

print("\nSTEP 5 : Storing Embeddings")

store_embeddings(embedded_chunks)

# ======================================================
# 6. Entity + Relation Extraction
# ======================================================

print("\nSTEP 6 : Extracting Knowledge")

processed_chunks = []

# Development mode
for chunk in chunks[:10]:

    entity_result = extract_entities(chunk)

    relation_result = extract_relations(entity_result)

    processed_chunks.append(relation_result)

print(f"Processed {len(processed_chunks)} chunks")

# ======================================================
# 7. Build Graph
# ======================================================

print("\nSTEP 7 : Building Knowledge Graph")

builder = KnowledgeGraphBuilder()

for chunk in processed_chunks:
    builder.add_chunk(chunk)

builder.print_statistics()

# ======================================================
# 8. Neo4j
# ======================================================

print("\nSTEP 8 : Uploading to Neo4j")

neo4j = Neo4jManager()

neo4j.create_constraints()

for chunk in processed_chunks:
    neo4j.insert_chunk(chunk)

neo4j.graph_statistics()

neo4j.close()

# ======================================================
# 9. Community Detection
# ======================================================

print("\nSTEP 9 : Community Detection")

graph = builder.get_graph()

detector = CommunityDetector(graph)

detector.detect_communities()

detector.print_statistics()

# ======================================================
# 10. Community Summaries
# ======================================================

print("\nSTEP 10 : Community Summaries")

summarizer = CommunitySummarizer(graph)

summarizer.generate()

summarizer.print_summaries()

print("\n")
print("=" * 60)
print("CORE GRAPHRAG PIPELINE COMPLETED")
print("=" * 60)
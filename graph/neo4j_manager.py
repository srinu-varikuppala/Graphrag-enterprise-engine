from neo4j import GraphDatabase

from config import (
    NEO4J_URI,
    NEO4J_USERNAME,
    NEO4J_PASSWORD
)


class Neo4jManager:
    """
    Handles all Neo4j operations.
    """

    def __init__(self):
        self.driver = GraphDatabase.driver(
            NEO4J_URI,
            auth=(NEO4J_USERNAME, NEO4J_PASSWORD)
        )

    def close(self):
        self.driver.close()

    # --------------------------------------------------
    # Constraints
    # --------------------------------------------------

    def create_constraints(self):
        """
        Create uniqueness constraint on Entity.name.
        """

        query = """
        CREATE CONSTRAINT entity_name_unique IF NOT EXISTS
        FOR (e:Entity)
        REQUIRE e.name IS UNIQUE
        """

        with self.driver.session() as session:
            session.run(query)

    # --------------------------------------------------
    # Nodes
    # --------------------------------------------------

    def add_node(self, entity):
        """
        Example:
        {
            "name": "McKinsey",
            "type": "Organization"
        }
        """

        entity_name = entity["name"].strip()
        entity_type = entity.get("type", "Unknown").strip()

        query = """
        MERGE (e:Entity {name: $name})
        ON CREATE SET
            e.type = $type
        ON MATCH SET
            e.type = COALESCE(e.type, $type)
        """

        with self.driver.session() as session:
            session.run(
                query,
                name=entity_name,
                type=entity_type
            )

    # --------------------------------------------------
    # Relationships
    # --------------------------------------------------

    def add_relationship(self, source, relation, target):
        """
        Creates relationship between existing nodes.
        """

        source = source.strip()
        target = target.strip()

        # Neo4j relationship names must not contain spaces or hyphens
        relation = (
            relation.strip()
            .upper()
            .replace(" ", "_")
            .replace("-", "_")
        )

        query = f"""
        MATCH (a:Entity {{name:$source}})
        MATCH (b:Entity {{name:$target}})
        MERGE (a)-[:{relation}]->(b)
        """

        with self.driver.session() as session:
            session.run(
                query,
                source=source,
                target=target
            )

    # --------------------------------------------------
    # Insert Chunk
    # --------------------------------------------------

    def insert_chunk(self, chunk):
        """
        Insert one extracted chunk into Neo4j.
        """

        # Create unique nodes
        for entity in chunk.get("entities", []):
            self.add_node(entity)

        # Create relationships
        for relation in chunk.get("relations", []):

            self.add_relationship(
                relation["source"],
                relation["relation"],
                relation["target"]
            )

    # --------------------------------------------------
    # Statistics
    # --------------------------------------------------

    def graph_statistics(self):
        """
        Print graph statistics.
        """

        with self.driver.session() as session:

            node_count = session.run("""
                MATCH (n)
                RETURN count(n) AS total
            """).single()["total"]

            relationship_count = session.run("""
                MATCH ()-[r]->()
                RETURN count(r) AS total
            """).single()["total"]

        print("\nNeo4j Statistics")
        print("-" * 40)
        print(f"Nodes          : {node_count}")
        print(f"Relationships  : {relationship_count}")
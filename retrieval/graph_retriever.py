from neo4j import GraphDatabase

from config import (
    NEO4J_URI,
    NEO4J_USERNAME,
    NEO4J_PASSWORD
)


class GraphRetriever:
    """
    Retrieves graph context from Neo4j.
    """

    def __init__(self):

        self.driver = GraphDatabase.driver(
            NEO4J_URI,
            auth=(NEO4J_USERNAME, NEO4J_PASSWORD)
        )

    def close(self):

        self.driver.close()

    def retrieve(self, entity_name, hops=1):
        """
        Retrieve neighboring nodes for an entity.

        Args:
            entity_name (str)
            hops (int)

        Returns:
            list
        """

        query = f"""
        MATCH (a:Entity {{name:$name}})
        MATCH path=(a)-[*1..{hops}]-(b)

        RETURN
            nodes(path) AS nodes,
            relationships(path) AS relationships
        """

        results = []

        with self.driver.session() as session:

            records = session.run(
                query,
                name=entity_name
            )

            for record in records:

                nodes = [
                    node["name"]
                    for node in record["nodes"]
                ]

                relations = [
                    relation.type
                    for relation in record["relationships"]
                ]

                results.append(
                    {
                        "nodes": nodes,
                        "relations": relations
                    }
                )

        return results
import networkx as nx


class KnowledgeGraphBuilder:
    """
    Builds a directed knowledge graph from extracted entities and relations.
    """

    def __init__(self):
        self.graph = nx.DiGraph()

    def add_chunk(self, chunk):
        """
        Add entities and relations from one processed chunk.

        Args:
            chunk (dict): Output from relation_extractor.py
        """

        # -------------------------
        # Add Nodes
        # -------------------------
        for entity in chunk["entities"]:
            entity_name = entity["name"]

            if not self.graph.has_node(entity_name):
                self.graph.add_node(entity_name,**entity)

        # -------------------------
        # Add Edges
        # -------------------------
        for relation in chunk["relations"]:

            source = relation["source"]
            target = relation["target"]
            relation_type = relation["relation"]

            if not self.graph.has_edge(source, target):

                self.graph.add_edge(
                    source,
                    target,
                    relation=relation_type
                )

    def number_of_nodes(self):
        return self.graph.number_of_nodes()

    def number_of_edges(self):
        return self.graph.number_of_edges()

    def print_statistics(self):

        print("\nKnowledge Graph Statistics")
        print("-" * 40)
        print(f"Nodes : {self.number_of_nodes()}")
        print(f"Edges : {self.number_of_edges()}")

    def display_edges(self):

        print("\nRelationships")
        print("-" * 40)

        for source, target, data in self.graph.edges(data=True):

            print(
                f"{source} "
                f"--[{data['relation']}]--> "
                f"{target}"
            )

    def export_graphml(self, file_path="graph/knowledge_graph.graphml"):
        """
        Export graph to GraphML.
        """

        nx.write_graphml(self.graph, file_path)

        print(f"\nGraph exported to: {file_path}")

    def get_graph(self):
        return self.graph
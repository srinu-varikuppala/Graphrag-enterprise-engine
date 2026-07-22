import networkx as nx
import igraph as ig
import leidenalg
from collections import Counter


class CommunityDetector:
    """
    Detect communities in a NetworkX graph using the Leiden algorithm.
    """

    def __init__(self, graph: nx.DiGraph):
        self.graph = graph

    def detect_communities(self):
        """
        Detect communities and assign a community ID to every node.
        """

        # Convert NetworkX -> iGraph
        ig_graph = ig.Graph.from_networkx(self.graph)

        # Run Leiden
        partition = leidenalg.find_partition(
            ig_graph,
            leidenalg.ModularityVertexPartition
        )

        communities = {}

        # Map communities back to NetworkX nodes
        for community_id, community in enumerate(partition):

            for vertex_id in community:

                node_name = ig_graph.vs[vertex_id]["_nx_name"]

                communities[node_name] = community_id

        # Save as node attribute
        nx.set_node_attributes(
            self.graph,
            communities,
            "community"
        )

        return communities

    def print_statistics(self):

        communities = nx.get_node_attributes(
            self.graph,
            "community"
        )

        counter = Counter(communities.values())

        print("\nCommunity Detection Results")
        print("-" * 40)

        print(f"Total Communities : {len(counter)}")

        print()

        for community_id, size in sorted(counter.items()):

            print(
                f"Community {community_id} : {size} nodes"
            )

    def show_communities(self):

        communities = nx.get_node_attributes(
            self.graph,
            "community"
        )

        grouped = {}

        for node, community in communities.items():

            grouped.setdefault(
                community,
                []
            ).append(node)

        print("\nDetected Communities")
        print("-" * 40)

        for community_id, nodes in grouped.items():

            print(f"\nCommunity {community_id}")

            for node in sorted(nodes):
                print(f"  • {node}")
import json
import time
from collections import defaultdict

from utils.llm import get_client, get_model

client = get_client()
MODEL = get_model()


class CommunitySummarizer:
    """
    Generates summaries for graph communities using an LLM.
    """

    def __init__(self, graph):

        self.graph = graph
        self.community_summaries = {}

    # ---------------------------------------------------------
    # Group Nodes by Community
    # ---------------------------------------------------------

    def group_by_community(self):

        communities = defaultdict(list)

        for node, data in self.graph.nodes(data=True):

            community = data.get("community")

            if community is not None:
                communities[community].append(node)

        return communities

    # ---------------------------------------------------------
    # Collect Relationships Inside Community
    # ---------------------------------------------------------

    def collect_relations(self, nodes):

        relations = []

        node_set = set(nodes)

        for source, target, data in self.graph.edges(data=True):

            if source in node_set and target in node_set:

                relations.append(
                    f"{source} --{data['relation']}--> {target}"
                )

        return relations

    # ---------------------------------------------------------
    # Build Prompt
    # ---------------------------------------------------------

    def build_prompt(
        self,
        community_id,
        nodes,
        relations
    ):

        prompt = f"""
You are an expert knowledge graph analyst.

Generate a concise summary of the following graph community.

Community ID:
{community_id}

Entities:
{json.dumps(nodes, indent=2)}

Relationships:
{json.dumps(relations, indent=2)}

Instructions:

1. Explain the overall topic.
2. Mention the important entities.
3. Mention the important relationships.
4. Keep the summary below 150 words.
5. Do not invent facts.
"""

        return prompt

    # ---------------------------------------------------------
    # Generate Summary Using LLM
    # ---------------------------------------------------------

    def summarize(self, prompt):

        try:

            print(f"\nUsing model: {MODEL}")

            response = client.chat.completions.create(

                model=MODEL,

                messages=[
                    {
                        "role": "system",
                        "content": "You summarize knowledge graph communities."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],

                temperature=0.2
            )

            return response.choices[0].message.content

        except Exception as error:

            print("\nSummary generation failed.")
            print(error)

            time.sleep(2)

            return "Summary generation failed."

    # ---------------------------------------------------------
    # Generate Community Summaries
    # ---------------------------------------------------------

    def generate(self):
        """
        Development Mode

        Generates summary for only ONE community
        to avoid OpenRouter rate limits.
        """

        communities = self.group_by_community()

        for community_id, nodes in communities.items():

            print(f"\nGenerating Summary for Community {community_id}")

            relations = self.collect_relations(nodes)

            prompt = self.build_prompt(
                community_id,
                nodes,
                relations
            )

            summary = self.summarize(prompt)

            self.community_summaries[community_id] = summary

            # Development Mode
            break

        return self.community_summaries

    # ---------------------------------------------------------
    # Print Summaries
    # ---------------------------------------------------------

    def print_summaries(self):

        print("\n")
        print("=" * 60)
        print("COMMUNITY SUMMARIES")
        print("=" * 60)

        for community_id, summary in self.community_summaries.items():

            print(f"\nCommunity {community_id}")
            print("-" * 60)

            print(summary)
            print()
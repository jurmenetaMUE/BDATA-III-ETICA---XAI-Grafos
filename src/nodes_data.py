import networkx as nx
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def get_nodes_data():
    G = nx.karate_club_graph()

    df = pd.DataFrame({
        "node": list(G.nodes()),
        "degree": dict(G.degree()).values(),
        "degree_centrality": nx.degree_centrality(G).values(),
        "betweenness": nx.betweenness_centrality(G).values(),
        "closeness": nx.closeness_centrality(G).values(),
        "eigenvector": nx.eigenvector_centrality(G).values(),
        "pagerank": nx.pagerank(G).values(),
        "clustering": nx.clustering(G).values(),
        "core_number": nx.core_number(G).values(),
        "community": [
            G.nodes[n]["club"] for n in G.nodes()
        ]
    })
    
    return df
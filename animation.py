import json
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.animation import PillowWriter
import numpy as np
from matplotlib.collections import LineCollection
import random
with open("data/followers_1.json", "r", encoding="utf-8") as file:
    followers_data = json.load(file)

with open("data/following.json", "r", encoding="utf-8") as file:
    following_data = json.load(file)

followers = [
    account["string_list_data"][0]["value"]
    for account in followers_data
]

following = [
    account["title"]
    for account in following_data["relationships_following"]
]

all_accounts = sorted(set(followers) | set(following))
anonymous_names = {
    username: f"User_{i:03d}"
    for i, username in enumerate(all_accounts, start=1)
}

followers = [anonymous_names[name] for name in followers]
following = [anonymous_names[name] for name in following]




print("followers:", len(followers))
print("following:", len(following))


#
mutual = set(followers) & set(following)
following_only = set(following) - set(followers)
followers_only = set(followers) - set(following)


#
G= nx.DiGraph()
G.add_node("YOU")

for username in followers:
    G.add_edge(username, "YOU")

for username in following:
    G.add_edge("YOU", username)


print("***Graph loaded successfully***")
print("Nodes:", G.number_of_nodes())
print("Edges:", G.number_of_edges())        

print("relationship groups")
print("mutual:", len(mutual))
print("following only:", len(following_only))
print("followers only:", len(followers_only))

pos = nx.spring_layout(G, seed=42 , k=0.25)
nodes = list(G.nodes())
positions = np.array([
    pos[node] for node in nodes
])
print("moving positions created")


fig, ax = plt.subplots(figsize=(12,12))
ax.set_title("my instagram social network", fontsize= 18)
ax.axis("off")
print("visualization window created!")



mutual_nodes = list(mutual)
following_nodes = list(following_only)
followers_nodes = list(followers_only)

mutual_scatter=nx.draw_networkx_nodes(
    G, pos,
    nodelist = mutual_nodes,
    node_color="green",
    node_size=10,
    ax=ax
)

following_scatter=nx.draw_networkx_nodes(
    G, pos,
    nodelist=following_nodes,
    node_color="blue",
    node_size=10,
    ax=ax

)

followers_scatter=nx.draw_networkx_nodes(
    G, pos,
    nodelist=followers_nodes,
    node_color= "orange",
    node_size=10,
    ax=ax

)

you_scatter=nx.draw_networkx_nodes(
    G, pos,
    nodelist=["YOU"],
    node_color="purple",
    node_size=300,
    ax=ax
)

def update(frame):
    movement = np.random.normal(0,0.003,positions.shape)
    new_positions = positions + movement
    ax.clear()
    ax.set_title("my instagram social network", fontsize = 18)
    ax.axis("off")

    nx.draw_networkx_nodes(
        G,
        dict(zip(nodes, new_positions)),
        nodelist=mutual_nodes,
        node_color="green",
        node_size=10,
        ax=ax
    )

    nx.draw_networkx_nodes(
        G,
        dict(zip(nodes, new_positions)),
        nodelist=following_nodes,
        node_color="blue",
        node_size=10,
        ax=ax
    )

    nx.draw_networkx_nodes(
            G,
            dict(zip(nodes, new_positions)),
            nodelist=followers_nodes,
            node_color="orange",
            node_size=10,
            ax=ax
    )        

    
    nx.draw_networkx_nodes(
            G,
            dict(zip(nodes, new_positions)),
            nodelist=["YOU"],
            node_color="purple",
            node_size=300,
            ax=ax
    )
ani = FuncAnimation(
    fig,
    update,
    frames=100,
    interval=50,
    repeat=False
)
ani.save(
    "instagram_network_animation.gif",
    writer=PillowWriter(fps=10)
)       
print("GIF created successfully!") 
plt.show()
        
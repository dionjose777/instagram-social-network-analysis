import json
import networkx as nx
import matplotlib.pyplot as plt

with open("data/followers_1.json", "r", encoding="utf-8") as file:
    followers_data= json.load(file)
with open("data/following.json", "r", encoding="utf-8") as file:
    following_data= json.load(file)

print("followers data type:", type(followers_data))
print("following data type:", type(following_data))

print("number of followers records:", len(followers_data))
print("number of following records:",len(following_data))

print("followers structure:", followers_data[0].keys())
print("following keys:", following_data.keys())
print("following structure:", type(following_data))

following_list = following_data["relationships_following"]
print("actual following count :", len(following_list))
print("Following record structure:", following_list[0].keys())

print("first following account:", following_list[0])


print("first account:", following_list[0]["title"])
print("first timestamp:", following_list[0]["string_list_data"][0]["timestamp"])
print("last account:", following_list[-1]["title"])
print("last timestamp:", following_list[-1]["string_list_data"][0]["timestamp"])

followers=[]

for account in followers_data:
    username = account["string_list_data"][0]["value"]
    followers.append(username)

following=[]

print("first following records:", following_list[0])

for account in following_list:
    username = account["title"]
    following.append(username)


print("total followers:", len(followers))
print("total following:", len(following))

print("first five followers:", followers[:5])
print("first five following:", following[:5])

mutual = set(followers) & set(following)
not_following_back =set(following) - set(followers)
i_dont_follow_back =set(followers) - set(following)
print("mutual connection:",  len(mutual))
print("not following me back:", len(not_following_back))
print("i dont follow back:", len(i_dont_follow_back))

#print("people i dont follow back:")
#for username in i_dont_follow_back:
 #   print(username)


#print("who dont follow me back:")
#for people in not_following_back:
 #   print(people)

G = nx.DiGraph()
G.add_node("YOU")

for username in followers:
    G.add_edge(username, "YOU")

for username in following:
    G.add_edge("YOU", username)

print("total nodes:", G.number_of_nodes())
print("total edges:", G.number_of_edges())

print("\n--- Network Analysis ---")

print("total nodes:", G.number_of_nodes())
print("total edges:", G.number_of_edges())

print("Number of followers:", len(followers))
print("Number of following:", len(following))

print("Mutual followers:", len(mutual))
print("Following only:", len(not_following_back))
print("Followers only:", len(i_dont_follow_back))

print("Network density:", nx.density(G))

print("\n----Instagram Clusters----")
print("Cluster 1 - Mutual:", len(mutual))
print("Cluster 2 - Following only:", len(not_following_back))
print("Cluster 3 - Followers only:", len(i_dont_follow_back))

plt.figure(figsize=(14,14))
pos = nx.spring_layout(G, seed=42, iterations=50)
nx.draw_networkx(
    G,
    pos,
    with_labels=False,
    node_size=10,
    arrows=True,
    arrowsize=5,
    width=0.3,
    alpha=0.6
)

plt.title("Instagaram Social Network")
plt.axis("off")

plt.savefig("intagram_network.png", dpi=300, bbox_inches="tight")
plt.show()


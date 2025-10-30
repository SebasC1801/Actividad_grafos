import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt


df = pd.read_csv("datos_red_social_usuarios.csv")


G = nx.Graph()


for _, row in df.iterrows():
    G.add_edge(row["user1"], row["user2"], weight=row["interactions"])


pos = nx.spring_layout(G, seed=42)

weights = [G[u][v]['weight'] for u, v in G.edges()]


plt.figure(figsize=(11, 8))
nx.draw(
    G, pos,
    with_labels=True,
    node_color="skyblue",
    node_size=800,
    font_size=9,
    width=[w / 2 for w in weights],   
    edge_color="gray"
)


edge_labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8)

plt.title("Gráfico de Flujo - Red Social de Usuarios", fontsize=14)
plt.show()


print("Número de usuarios:", G.number_of_nodes())
print("Número de conexiones:", G.number_of_edges())

# Usuario más conectado
degree_centrality = nx.degree_centrality(G)
most_connected = max(degree_centrality, key=degree_centrality.get)
print("Usuario más conectado:", most_connected)


user_a = input("Ingrese el primer usuario: ")
user_b = input("Ingrese el segundo usuario: ")

if user_a in G and user_b in G:
    try:
        path = nx.shortest_path(G, source=user_a, target=user_b, weight="weight")
        print(f"Ruta más corta entre {user_a} y {user_b}: {path}")
    except nx.NetworkXNoPath:
        print(f"No hay ruta entre {user_a} y {user_b}.")
else:
    print("Uno o ambos usuarios no existen en la red.")


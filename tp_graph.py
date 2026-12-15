def parse_graph(filename):
    d={}
    with open(filename,"r") as f:
        for line in f:
            line.rstrip()
            g=line.split(",")
            if g[0] not in d:
                d[g[0]]={g[1]:int(g[2])}
            else:
                d[g[0]][g[1]]=int(g[2])
    a=[]
    for x in d: 
        for y in d[x]:
            if y not in d: 
               a.append(y)
    for y in a:
        d[y]={}
    return d

print(parse_graph("data/graph.csv"))


G = {
    'a': {'b': 7, 'd': 9, 'c': 14},
    'b': {'d': 10, 'e': 15},
    'c': {'d': 2, 'f': 9},
    'd': {'e': 11},
    'e': {'f': 6},
    'f' : {},
}


print(parse_graph("data/graph.csv"==G))




def number_vertices(G):
    return len(G)

print(number_vertices(G))

reach= parse_graph("data/reach.csv")

# pour le visualiser:
# installer graphviz avec 
# conda install graphviz
# (sinon ce n'est pas du tout critique)

try:
    from IPython.display import display
    from data.graphs import to_graphviz
    with open("data/reach.json") as f:
        reach = json.load(f)
    display(to_graphviz(reach, "neato"))
except Exception as exc:
    print("graphical output not available, but no worries....")
    # print(f"{type(exc)}: {exc}")



# # Q: Quelles méthodes est-ce que vous voyez pour éviter justement de boucler (pour éviter de repasser plusieurs fois au même endroit ?) : 
# # R: Stocker dans un dictionnaire les sommets déjà visités

# # Q : Quand est-ce qu’on s’arrête ?
# # R : On se cree une liste de sommets à visiter 

G_expected_reachables = [
    ('a', {'a', 'b', 'c', 'd', 'e', 'f'}),
    ('b', {'b', 'd', 'e', 'f'}),
    ('c', {'c', 'd', 'e', 'f'}),
    ('d', {'d', 'e', 'f'}),
    ('e', {'e', 'f'}),
    ('f', {'f'}),
]



def reachables(graph,s):
    L=set(s)   
    avisiter=[s]
    while len(avisiter)!=0:
        enattente=[]
        for x in avisiter:
            for y in graph[x]:
                if y not in L:
                    enattente.append(y)
                    L.add(y)
        avisiter=enattente
    return L 


# # pareil sur le graphe témoin du départ
# # on énumère à la main les sommets à tester 
# # et les résultats attendus

# # pareil sur le graphe témoin du départ
# # on énumère à la main les sommets à tester 
# # et les résultats attendus

G_expected_reachables = [
    ('a', {'a', 'b', 'c', 'd', 'e', 'f'}),
    ('b', {'b', 'd', 'e', 'f'}),
    ('c', {'c', 'd', 'e', 'f'}),
    ('d', {'d', 'e', 'f'}),
    ('e', {'e', 'f'}),
    ('f', {'f'}),
]

# # on vérifie pour chacun qu'on
# # obtient bien le résultat attendu
for (vertex, expected_reachables) in G_expected_reachables:
    computed = reachables(G, vertex)
    if computed != expected_reachables:
        print(f"ERROR since {vertex}: found {computed} != {expected_reachables}")
    else:
        print(f"OK since {vertex} → {computed}")


def shortest_distance(graph,v1,v2, distance = float('inf')):
    if v1==v2:
        return 0
    if v2 not in reachables(graph,v1):
        return("Pas de chemin entre v1 et v2")
    for x in graph[v1]:
        l=0
        if v2 in reachables(graph,x):
           l=graph[v1][x]+shortest_distance(graph,x,v2, distance)
           if l<distance:
               distance=l
    return distance 

print(shortest_distance(G, 'a', 'f') == 23)


def shortest_path(graph, v1, v2, distance = float('inf')):
    if v1 == v2:
        return (0, [v1])
    if v2 not in reachables(graph, v1):
        return (float('inf'), [])
    path = []
    for x in graph[v1]:
        if v2 in reachables(graph, x):
            d, p = shortest_path(graph, x, v2, distance)
            l = graph[v1][x] + d
            if l < distance:
                distance = l
                path = [v1] + p
    return (distance, path)


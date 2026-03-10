# -------------------------------------------------
# EDIT THIS FILE TO IMPLEMENT KRUSKALS.
# Function turns a graph into a minimum spanning tree using Kruskal's.
#
# __author__ = 'Karanpreet Singh'
# __copyright__ = 'Copyright 2025, RMIT University'
# -------------------------------------------------

from graph.graph import Graph


def kruskalMST(graph: Graph) -> Graph:
    """
    Constructs and returns the minimum spanning tree (MST) of the given graph using Kruskal's algorithm.
    The returned graph is of the same type (matrix or list) and contains only the MST edges.

    @param graph: A Graph object implementing the required interface.
    @returns A new Graph object representing the MST.
    """

    # just return an empty graph if the graph is empty
    if not graph.getVertices():
        return type(graph)(graph.rows, graph.cols)

    # We know the MST will have the same number of nodes as the original input graph
    mst = type(graph)(graph.rows, graph.cols)
    mst.addVertices(graph.getVertices())

    # IMPLEMENT ME HERE
    #collecting all edges with weigth w
    Edges = []
    
   # Visited = set()
    for i in graph.getVertices():
        for j in graph.neighbours(i):
            k = graph.getWeight(i,j)
            if (k>0) and ((j,i,k) not in Edges):
                Edges.append((k,i,j)) #(weight , i , j)

    def getWeightSort(edge):
        return edge[0]
    #print(Edges)
    Edges.sort(key = getWeightSort) # sort by ascending 
    #print(Edges)
    
    parent = {i:i for i in graph.getVertices() }
    
    numEdge = 0
    reqEdges = len(graph.getVertices()) -1
    
    for k, i , j in Edges:
        if union(i,j, parent):
            mst.addEdge(i,j,k)
            numEdge += 1
            if numEdge == reqEdges: #condition if required edges are present end
                break
                
                    
    
    return mst


def find(coord, parent):
    """
    Recursively finds the root of the set containing `coord` using path compression.

    @param coord: The coordinate whose set root is being queried.
    @param parent: A mapping from each coordinate to its parent in the disjoint set forest.

    @returns: The root coordinate of the set containing `coord`.
    """
    if parent[coord] != coord:
        parent[coord] = find(parent[coord], parent)
    return parent[coord]


def union(a, b, parent):
    """
    Attempts to unite the sets containing `a` and `b`.

    @param a: First coordinate.
    @param b: Second coordinate.
    @param parent: Disjoint set parent mapping.

    @returns: True if the union was successful (i.e., no cycle formed), False otherwise.
    """

    root_a = find(a, parent)
    root_b = find(b, parent)
    if root_a != root_b:
        parent[root_b] = root_a
        return True
    return False

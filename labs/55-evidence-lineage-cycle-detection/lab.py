def roots(graph, node, active=frozenset()):
    if node in active or node not in graph:
        return None
    parents = graph[node]
    if not parents:
        return frozenset([node])
    result = set()
    for parent in parents:
        found = roots(graph, parent, active | {node})
        if found is None:
            return None
        result.update(found)
    return frozenset(result)

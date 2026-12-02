def audit_lineage(graph, start, budget):
    """Iterative DFS for small, trusted-format synthetic source graphs."""
    if type(budget) is not int or budget < 1:
        raise ValueError("positive integer budget required")
    active, done, roots = set(), set(), set()
    stack = [(start, False)]
    visits = 0
    while stack:
        node, leaving = stack.pop()
        if leaving:
            active.remove(node)
            done.add(node)
            continue
        if node in active:
            return "cycle", []
        if node in done:
            continue
        if node not in graph:
            return "missing", []
        visits += 1
        if visits > budget:
            return "budget_exceeded", []
        active.add(node)
        parents = graph[node]
        if not parents:
            roots.add(node)
        stack.append((node, True))
        stack.extend((parent, False) for parent in reversed(parents))
    return "ok", sorted(roots)

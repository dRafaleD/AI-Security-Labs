def assess(claim, records, allowed, minimum_roots=2):
    if type(minimum_roots) is not int or minimum_roots < 1:
        raise ValueError("invalid corroboration threshold")
    values, roots = set(), set()
    for source, root, value in records:
        if source not in allowed:
            continue
        values.add(value)
        if root and value == claim:
            roots.add(root)
    if len(values) > 1:
        return "conflict", len(roots)
    if not values:
        return "missing", 0
    if claim not in values:
        return "contradicted", 0
    return ("supported" if len(roots) >= minimum_roots else "insufficient"), len(roots)

if __name__ == "__main__":
    print(assess(7, [("a","A",7), ("b","A",7)], {"a","b"}))

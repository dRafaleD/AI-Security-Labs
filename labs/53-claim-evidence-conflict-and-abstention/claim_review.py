def review(claim, evidence, allowed):
    values = {value for source, value in evidence if source in allowed}
    if not values:
        return "missing"
    if len(values) > 1:
        return "conflict"
    return "supported" if claim in values else "contradicted"

if __name__ == "__main__":
    assert review(12, [("a", 12), ("b", 15)], {"a", "b"}) == "conflict"
    assert review(12, [("a", 12), ("b", 15)], {"a"}) == "supported"
    assert review(12, [("b", 12)], {"a"}) == "missing"
    assert review(12, [("a", 15)], {"a"}) == "contradicted"
    assert review(12, [("a", 12), ("a", 12)], {"a"}) == "supported"
    print("5 cases passed")

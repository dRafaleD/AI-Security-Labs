def review(graph, limit):
    if type(limit) is not int or limit < 0:
        raise ValueError("invalid limit")
    count = sum(len(parents) for parents in graph.values())
    return ("ok", count) if count <= limit else ("over_budget", None)

if __name__ == "__main__":
    assert review({"a":["b","b"],"b":[]},2)==("ok",2)
    assert review({"a":["b","b"]},1)==("over_budget",None)
    assert review({},0)==("ok",0)
    print("3 checks passed")

def accept_roots(status, roots, approved):
    if status != "ok":
        return False
    roots = set(roots)
    return bool(roots) and roots <= set(approved)

if __name__ == "__main__":
    assert accept_roots("ok",["a"],["a","b"])
    assert not accept_roots("ok",["a","x"],["a"])
    assert not accept_roots("ok",[],["a"])
    assert not accept_roots("cycle",["a"],["a"])
    print("4 checks passed")

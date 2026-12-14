# MST Blitz: Kruskal with union-find (path halving + union by size).
# All ints are parsed in one C-speed split/map pass; edges are (w, u, v)
# tuples so the built-in sort orders by weight with no key function.
import os


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b"-1\n"
    n, m = nums[0], nums[1]
    if n <= 1:
        return b"0\n"
    edges = []
    append = edges.append
    i = 2
    for _ in range(m):
        u = nums[i]; v = nums[i + 1]; w = nums[i + 2]; i += 3
        if u != v:
            append((w, u, v))
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # find u with path halving
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            return (str(total) + "\n").encode()
    return b"-1\n"


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(indir)[0]
    with open(os.path.join(indir, name), "rb") as f:
        data = f.read()
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, name.rsplit(".", 1)[0] + ".out"), "wb") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()

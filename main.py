import os
from operator import itemgetter

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    names = os.listdir(INPUT_DIR)
    in_path = os.path.join(INPUT_DIR, names[0])
    case_id = names[0][:-3] if names[0].endswith(".in") else names[0]
    with open(in_path, "rb") as f:
        data = f.read()

    nums = map(int, data.split())
    n = next(nums)
    m = next(nums)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, case_id + ".out")

    if n == 1:
        with open(out_path, "w") as f:
            f.write("0\n")
        return
    if m == 0:
        with open(out_path, "w") as f:
            f.write("-1\n")
        return

    edges = list(zip(nums, nums, nums))
    edges.sort(key=itemgetter(2))

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    for u, v, w in edges:
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        ru = u
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        rv = v
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break

    answer = total if taken == need else -1
    with open(out_path, "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()

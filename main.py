import os
from _json import make_scanner


class _Ctx:
    object_hook = None
    object_pairs_hook = None
    parse_int = int
    parse_float = float
    parse_constant = float
    strict = True
    memo = {}


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    data = open(in_dir + "/" + name, "rb").read()

    # The input is plain decimal integers separated by single spaces and
    # newlines, so turning the separators into commas yields a JSON array.
    # The C scanner then parses every integer (weights up to 2^62 - 1 stay
    # exact Python ints) faster than split() + map(int, ...).
    text = b"[" + data.translate(_TABLE).rstrip(b",") + b"]"
    vals = make_scanner(_Ctx())(text.decode(), 0)[0]
    n = vals[0]
    m = vals[1]

    if n == 1:
        answer = 0
    elif m < n - 1:
        answer = -1
    else:
        us = vals[2::3]
        vs = vals[3::3]
        ws = vals[4::3]
        del vals, data, text
        # Sort edge indices by weight: the key extraction and the sort
        # itself both run in C, and no per-edge tuple is ever built.
        order = list(range(m))
        order.sort(key=ws.__getitem__)

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for i in order:
            u = us[i]
            v = vs[i]
            pu = parent[u]
            pv = parent[v]
            if pu == pv:
                # A loop, or both ends already share a parent: same tree.
                continue
            ru = pu
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = pv
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru == rv:
                continue
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                break
        answer = total if taken == need else -1

    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    fd = os.open(out_dir + "/" + out_name,
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    os.write(fd, (str(answer) + "\n").encode())
    os.close(fd)


_TABLE = bytes.maketrans(b" \n", b",,")

main()
# The answer is written and closed; skip interpreter shutdown so the
# process does not spend timed CPU tearing down hundreds of thousands
# of integer objects.
os._exit(0)

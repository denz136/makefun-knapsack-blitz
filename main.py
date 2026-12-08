import os

def solve_case(n, W, items):
    # usable items only
    us = [(w, v) for (w, v) in items if w <= W]
    n_us = len(us)
    if n_us == 0 or W == 0:
        return 0
    tw = sum(w for w, _ in us)
    tv = sum(v for _, v in us)
    if tw <= W:
        return tv
    # bound 3: meet in the middle for small n
    if n_us <= 30:
        a = us[:n_us // 2]
        b = us[n_us // 2:]
        def gen(half):
            res = [(0, 0)]
            for w, v in half:
                res += [(pw + w, pv + v) for (pw, pv) in res if pw + w <= W]
            # prune dominated: sort by weight, keep strictly increasing value
            res.sort()
            out = []
            best = -1
            for w, v in res:
                if v > best:
                    out.append((w, v))
                    best = v
            return out
        ga = gen(a)
        gb = gen(b)
        best = 0
        i = len(gb) - 1
        # two pointer: for each wa, find max vb with wa+wvb<=W
        import bisect
        bws = [w for w, _ in gb]
        bvs = []
        run = 0
        for w, v in gb:
            run = max(run, v)
            bvs.append(run)
        for wa, va in ga:
            rem = W - wa
            j = bisect.bisect_right(bws, rem) - 1
            if j >= 0:
                t = va + bvs[j]
                if t > best:
                    best = t
        return best
    # bound 2: DP over values when n*tv small
    if n_us * tv <= 2_000_000:
        INF = float('inf')
        maxv = tv
        dp = [INF] * (maxv + 1)
        dp[0] = 0
        for w, v in us:
            if v == 0:
                continue
            row = dp
            for val in range(maxv, v - 1, -1):
                c = row[val - v]
                if c != INF and c + w < row[val]:
                    row[val] = c + w
        best = 0
        for val in range(maxv, -1, -1):
            if dp[val] <= W:
                best = val
                break
        return best
    # bound 1: DP over capacities (n*W <= 2e6); W may be huge but bound guarantees small W here
    cap = W
    dp = [0] * (cap + 1)
    for w, v in us:
        if v == 0:
            continue
        # single pass descending
        if w <= cap:
            for c in range(cap, w - 1, -1):
                t = dp[c - w] + v
                if t > dp[c]:
                    dp[c] = t
    return dp[cap]

def main():
    d = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    names = sorted(f for f in os.listdir(d) if f.endswith('.in'))
    name = names[0]
    with open(os.path.join(d, name), 'rb') as f:
        data = f.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for _ in range(T):
        n = int(data[idx]); W = int(data[idx + 1]); idx += 2
        items = []
        for _ in range(n):
            items.append((int(data[idx]), int(data[idx + 1])))
            idx += 2
        out.append(str(solve_case(n, W, items)))
    od = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    os.makedirs(od, exist_ok=True)
    with open(os.path.join(od, name[:-3] + '.out'), 'wb') as f:
        f.write(('\n'.join(out) + '\n').encode())

main()

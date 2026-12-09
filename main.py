import os

# Reads the single batch file in /input/, writes answers to /output/.
# Never reads stdin: it is closed during grading.
def main():
    names = os.listdir('/input')
    name = names[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    lines = data.split(b'\n')
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        line = lines[idx]
        idx += 1
        sp = line.find(b' ')
        r = int(line[:sp])
        c = int(line[sp + 1:])
        w = c + 2
        grid = bytearray(b'#' * (w * (r + 2)))
        s = -1
        e = -1
        base = w + 1
        for _row in range(r):
            row = lines[idx]
            idx += 1
            grid[base:base + c] = row
            j = row.find(b'S')
            if j >= 0:
                s = base + j
            j = row.find(b'E')
            if j >= 0:
                e = base + j
            base += w
        # Bidirectional BFS. dist: 0 unseen, +k reached from S at depth k-1,
        # -k reached from E at depth k-1.
        dist = [0] * len(grid)
        dist[s] = 1
        dist[e] = -1
        qs = [s]
        qe = [e]
        qsa = qs.append
        qea = qe.append
        hs = 0
        he = 0
        ds = 0
        de = 0
        ans = -1
        g = grid
        dt = dist
        while hs < len(qs) and he < len(qe):
            if len(qs) - hs <= len(qe) - he:
                ds += 1
                nds = ds + 1
                end = len(qs)
                while hs < end:
                    cur = qs[hs]
                    hs += 1
                    nb = cur - 1
                    if g[nb] != 35:
                        v = dt[nb]
                        if v == 0:
                            dt[nb] = nds
                            qsa(nb)
                        elif v < 0:
                            ans = ds - v - 1
                            hs = len(qs)
                            he = len(qe)
                            break
                    nb = cur + 1
                    if g[nb] != 35:
                        v = dt[nb]
                        if v == 0:
                            dt[nb] = nds
                            qsa(nb)
                        elif v < 0:
                            ans = ds - v - 1
                            hs = len(qs)
                            he = len(qe)
                            break
                    nb = cur - w
                    if g[nb] != 35:
                        v = dt[nb]
                        if v == 0:
                            dt[nb] = nds
                            qsa(nb)
                        elif v < 0:
                            ans = ds - v - 1
                            hs = len(qs)
                            he = len(qe)
                            break
                    nb = cur + w
                    if g[nb] != 35:
                        v = dt[nb]
                        if v == 0:
                            dt[nb] = nds
                            qsa(nb)
                        elif v < 0:
                            ans = ds - v - 1
                            hs = len(qs)
                            he = len(qe)
                            break
            else:
                de += 1
                nde = de + 1
                end = len(qe)
                while he < end:
                    cur = qe[he]
                    he += 1
                    nb = cur - 1
                    if g[nb] != 35:
                        v = dt[nb]
                        if v == 0:
                            dt[nb] = -nde
                            qea(nb)
                        elif v > 0:
                            ans = de + v - 1
                            hs = len(qs)
                            he = len(qe)
                            break
                    nb = cur + 1
                    if g[nb] != 35:
                        v = dt[nb]
                        if v == 0:
                            dt[nb] = -nde
                            qea(nb)
                        elif v > 0:
                            ans = de + v - 1
                            hs = len(qs)
                            he = len(qe)
                            break
                    nb = cur - w
                    if g[nb] != 35:
                        v = dt[nb]
                        if v == 0:
                            dt[nb] = -nde
                            qea(nb)
                        elif v > 0:
                            ans = de + v - 1
                            hs = len(qs)
                            he = len(qe)
                            break
                    nb = cur + w
                    if g[nb] != 35:
                        v = dt[nb]
                        if v == 0:
                            dt[nb] = -nde
                            qea(nb)
                        elif v > 0:
                            ans = de + v - 1
                            hs = len(qs)
                            he = len(qe)
                            break
        out.append(str(ans))
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name[:-3] + '.out', 'wb') as f:
        f.write(('\n'.join(out) + '\n').encode())

main()

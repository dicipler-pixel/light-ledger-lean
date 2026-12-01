from itertools import combinations

RULERS_TEXT = '''
4: 0 1 4 6
5: 0 1 4 9 11
5: 0 2 7 8 11
6: 0 1 4 10 12 17
6: 0 1 4 10 15 17
6: 0 1 8 11 13 17
6: 0 1 8 12 14 17
7: 0 1 4 10 18 23 25
7: 0 1 7 11 20 23 25
7: 0 1 11 16 19 23 25
7: 0 2 3 10 16 21 25
7: 0 2 7 13 21 22 25
8: 0 1 4 9 15 22 32 34
9: 0 1 5 12 25 27 35 41 44
10: 0 1 6 10 23 26 34 41 53 55
11: 0 1 4 13 28 33 47 54 64 70 72
11: 0 1 9 19 24 31 52 56 58 69 72
12: 0 2 6 24 29 40 43 55 68 75 76 85
13: 0 2 5 25 37 43 59 70 85 89 98 99 106
14: 0 4 6 20 35 52 59 77 78 86 89 99 122 127
15: 0 4 20 30 57 59 62 76 100 111 123 136 144 145 151
16: 0 1 4 11 26 32 56 68 76 115 117 134 150 163 168 177
17: 0 5 7 17 52 56 67 80 81 100 122 138 159 165 168 191 199
18: 0 2 10 22 53 56 82 83 89 98 130 148 153 167 188 192 205 216
19: 0 1 6 25 32 72 100 108 120 130 153 169 187 190 204 231 233 242 246
20: 0 1 8 11 68 77 94 116 121 156 158 179 194 208 212 228 240 253 259 283
21: 0 2 24 56 77 82 83 95 129 144 179 186 195 255 265 285 293 296 310 329 333
22: 0 1 9 14 43 70 106 122 124 128 159 179 204 223 253 263 270 291 330 341 353 356
23: 0 3 7 17 61 66 91 99 114 159 171 199 200 226 235 246 277 316 329 348 350 366 372
24: 0 9 33 37 38 97 122 129 140 142 152 191 205 208 252 278 286 326 332 353 368 384 403 425
25: 0 12 29 39 72 91 146 157 160 161 166 191 207 214 258 290 316 354 372 394 396 431 459 467 480
26: 0 1 33 83 104 110 124 163 185 200 203 249 251 258 314 318 343 356 386 430 440 456 464 475 487 492
'''

def parse_rulers():
    ans=[]
    for line in RULERS_TEXT.splitlines():
        if not line.strip(): continue
        k, vals=line.split(':')
        a=tuple(map(int,vals.split()))
        assert len(a)==int(k)
        ans.append(a)
    return ans

def diff_pairs(a):
    d={}
    for i,j in combinations(range(len(a)),2):
        x=a[j]-a[i]
        assert x not in d, (a,x,d.get(x),(i,j))
        d[x]=(i,j)
    return d

def compress(a,t):
    return a[:t]+tuple(x-1 for x in a[t:])

def witnesses(a,t):
    b=compress(a,t)
    if any(b[i]>=b[i+1] for i in range(len(b)-1)):
        return [('nonpositive gap',)]
    d=diff_pairs(a)
    out=[]
    for j in range(t,len(a)):
        for i in range(t):
            cross=a[j]-a[i]-1
            if cross in d:
                u,v=d[cross]
                if v<t or u>=t:
                    out.append((i,j,u,v,cross,cross+1))
    return out

def is_sidon(a):
    try: diff_pairs(a); return True
    except AssertionError: return False

if __name__=='__main__':
    for a in parse_rulers():
        diff_pairs(a)
        ws=[witnesses(a,t) for t in range(1,len(a))]
        unique_cross=set(); unique_adj=set()
        for ww in ws:
            for w in ww:
                if w[0]!='nonpositive gap':
                    unique_cross.add(w[-1]); unique_adj.add((w[-2],w[-1]))
        stable=all(ww for ww in ws)
        print(f'k={len(a):2d} D={a[-1]:3d} stable={stable} complications={sum(map(len,ws)):3d} cross_diffs={len(unique_cross):3d} adj_pairs={len(unique_adj):3d} unit_gaps={sum(a[i+1]-a[i]==1 for i in range(len(a)-1))}')
        if not stable:
            print('  failed at', [t for t,ww in enumerate(ws,1) if not ww])

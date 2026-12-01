#!/usr/bin/env python3
"""Bit-parallel finite evaluation of every selection for the singer FOF files."""
from itertools import product
from evaluate_fof import ROOT, read_formulae


class AllSelections:
    def __init__(self, v):
        self.v = v
        self.domain = tuple(f"z{i}" for i in range(v))
        self.count = 1 << v
        self.ALL = (1 << self.count) - 1
        self.sub = {(f"z{i}", f"z{j}"): f"z{(i-j)%v}"
                    for i in range(v) for j in range(v)}
        self.selected = {}
        for i in range(v):
            bits = 0
            bit = 1 << i
            for mask in range(self.count):
                if mask & bit:
                    bits |= 1 << mask
            self.selected[(f"z{i}",)] = bits

    def boolean(self, value):
        return self.ALL if value else 0

    def value(self, term, env):
        if term[0] == "name":
            return env.get(term[1], term[1])
        _, name, args = term
        if name != "sub":
            raise ValueError(name)
        values = tuple(self.value(arg, env) for arg in args)
        return self.sub[values]

    def evaluate(self, node, env=None):
        env = {} if env is None else env
        op = node[0]
        if op in ("=", "!="):
            same = self.value(node[1], env) == self.value(node[2], env)
            return self.boolean(same if op == "=" else not same)
        if op == "truth":
            _, (_, name, args) = node
            if name != "selected":
                raise ValueError(name)
            values = tuple(self.value(arg, env) for arg in args)
            return self.selected[values]
        if op == "not":
            return self.ALL ^ self.evaluate(node[1], env)
        if op == "&":
            return self.evaluate(node[1], env) & self.evaluate(node[2], env)
        if op == "|":
            return self.evaluate(node[1], env) | self.evaluate(node[2], env)
        if op == "=>":
            return (self.ALL ^ self.evaluate(node[1], env)) | self.evaluate(node[2], env)
        if op == "<=":
            return (self.ALL ^ self.evaluate(node[2], env)) | self.evaluate(node[1], env)
        if op == "<=>":
            left = self.evaluate(node[1], env)
            right = self.evaluate(node[2], env)
            return self.ALL ^ (left ^ right)
        if op in ("!", "?"):
            answer = self.ALL if op == "!" else 0
            for values in product(self.domain, repeat=len(node[1])):
                extended = dict(env)
                extended.update(zip(node[1], values))
                result = self.evaluate(node[2], extended)
                answer = answer & result if op == "!" else answer | result
                if op == "!" and answer == 0:
                    return 0
                if op == "?" and answer == self.ALL:
                    return self.ALL
            return answer
        raise ValueError(node)


def solutions_via_fof(v):
    path = ROOT / f"singer_z{v}.p"
    forms = read_formulae(path)
    engine = AllSelections(v)
    satisfying = engine.ALL
    for _, _, body in forms:
        satisfying &= engine.evaluate(body)
    return len(forms), [mask for mask in range(engine.count) if satisfying & (1 << mask)]


def direct_solutions(v):
    answer = []
    for mask in range(1 << v):
        D = tuple(i for i in range(v) if mask & (1 << i))
        counts = [0] * v
        for x in D:
            for y in D:
                if x != y:
                    counts[(x-y) % v] += 1
        if all(counts[d] == 1 for d in range(1, v)):
            answer.append(mask)
    return answer


def main():
    for v in (5, 7, 13):
        nforms, actual = solutions_via_fof(v)
        direct = direct_solutions(v)
        assert actual == direct, (v, actual, direct)
        sets = [tuple(i for i in range(v) if mask & (1 << i)) for mask in actual]
        print(f"singer_z{v}.p: {nforms} formulae parsed; all {1 << v} selected predicates evaluated at once")
        print(f"  {len(actual)} satisfying predicates, exactly matching direct enumeration")
        print(f"  sets={sets if v < 13 else str(len(sets)) + ' sets (all 52 satisfied)'}")
    print("Bit-parallel finite evaluation passed. It is not an ATP run or SZS result.")


if __name__ == "__main__":
    main()

import itertools

class PropositionalLogic:

    # 🔹 Logical Operations
    def NOT(self, p):
        return not p

    def AND(self, p, q):
        return p and q

    def OR(self, p, q):
        return p or q

    def IMPLIES(self, p, q):
        return (not p) or q

    def IFF(self, p, q):
        return p == q


class TruthTable:

    def __init__(self):
        self.logic = PropositionalLogic()

    def generate(self, expr, vars, title):
        print("\n=== " + title + " ===")
        print(" | ".join(vars) + " | Result")
        print("-" * (len(vars) * 6))

        for vals in itertools.product([False, True], repeat=len(vars)):
            d = dict(zip(vars, vals))
            res = expr(**d)
            print(" | ".join('T' if v else 'F' for v in vals), "|", 'T' if res else 'F')

        print()


# 🔷 Create object
tt = TruthTable()
L = tt.logic


# 🔷 Expressions

# 1. ~P -> Q
tt.generate(lambda P, Q: L.IMPLIES(L.NOT(P), Q),
            ['P', 'Q'],
            "~P → Q")

# 2. ~P ∧ ~Q
tt.generate(lambda P, Q: L.AND(L.NOT(P), L.NOT(Q)),
            ['P', 'Q'],
            "~P ∧ ~Q")

# 3. ~P ∨ ~Q
tt.generate(lambda P, Q: L.OR(L.NOT(P), L.NOT(Q)),
            ['P', 'Q'],
            "~P ∨ ~Q")

# 4. ~P -> ~Q
tt.generate(lambda P, Q: L.IMPLIES(L.NOT(P), L.NOT(Q)),
            ['P', 'Q'],
            "~P → ~Q")

# 5. ~P ↔ ~Q
tt.generate(lambda P, Q: L.IFF(L.NOT(P), L.NOT(Q)),
            ['P', 'Q'],
            "~P ↔ ~Q")

# 6. (P ∨ Q) ∧ (~P -> Q)
tt.generate(lambda P, Q: L.AND(L.OR(P, Q), L.IMPLIES(L.NOT(P), Q)),
            ['P', 'Q'],
            "(P ∨ Q) ∧ (~P → Q)")

# 7. (P ∨ Q) -> ~R
tt.generate(lambda P, Q, R: L.IMPLIES(L.OR(P, Q), L.NOT(R)),
            ['P', 'Q', 'R'],
            "(P ∨ Q) → ~R")

# 8. ((P∨Q)->~R) ↔ ((~P∧~Q)->~R)
tt.generate(lambda P, Q, R:
            L.IFF(
                L.IMPLIES(L.OR(P, Q), L.NOT(R)),
                L.IMPLIES(L.AND(L.NOT(P), L.NOT(Q)), L.NOT(R))
            ),
            ['P', 'Q', 'R'],
            "((P∨Q)→~R) ↔ ((~P∧~Q)→~R)")

# 9. ((P->Q)∧(Q->R))->(Q->R)
tt.generate(lambda P, Q, R:
            L.IMPLIES(
                L.AND(L.IMPLIES(P, Q), L.IMPLIES(Q, R)),
                L.IMPLIES(Q, R)
            ),
            ['P', 'Q', 'R'],
            "((P→Q)∧(Q→R)) → (Q→R)")

# 10. (P->(Q∨R)) -> (~P∧~Q∧~R)
tt.generate(lambda P, Q, R:
            L.IMPLIES(
                L.IMPLIES(P, L.OR(Q, R)),
                L.AND(L.NOT(P), L.AND(L.NOT(Q), L.NOT(R)))
            ),
            ['P', 'Q', 'R'],
            "(P→(Q∨R)) → (~P∧~Q∧~R)")
import itertools

def check_tautology():
    tautology = True
    for p, q in itertools.product([True, False], repeat=2):
        implies = not (p and q) or p
        print(f"p={p}, q={q}, (p ∧ q) → p = {implies}")
        if not implies:
            tautology = False
    print(f"\nKesimpulan: {'TAUTOLOGI' if tautology else 'BUKAN TAUTOLOGI'}")

check_tautology()
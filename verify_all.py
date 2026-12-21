import random
from fractions import Fraction
rng = random.Random(20049)
for _ in range(5000):
    H1 = Fraction(rng.randint(50, 70), 1); H2 = H1 + Fraction(rng.randint(1, 15), 1); L = H2 + Fraction(rng.randint(1, 15), 1)
    assert (L - H1) - (L - H2) == H2 - H1 > 0 and (L - H2) / L < (L - H1) / L
    p = Fraction(rng.randint(10, 70), 100); dp = Fraction(rng.randint(1, 20), 100)
    s = Fraction(rng.randint(10, 70), 100); ds = Fraction(rng.randint(1, 20), 100)
    assert (p + dp) * (s + ds) - p * s == p * ds + s * dp + dp * ds > p * ds + s * dp
assert (85 - 68) - (85 - 76) == 8 and Fraction(85 - 76, 85) < Fraction(85 - 68, 85)
print("HLTH-20049 VERIFY_ALL_PASS (5000 trials)")

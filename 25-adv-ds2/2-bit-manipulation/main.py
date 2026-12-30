"""
Bit Manipulation (Count Set Bits) — rebuild-it-cold walkthrough.

SCENARIO:    A permissions table stores each of 10,000 roles as a 64-bit mask, and only a few
             flags are set per role. How many flags are granted in total? Testing all 64 bit
             positions per role costs 64 steps each; clearing the lowest set bit repeatedly
             costs one step per granted flag.
PATTERN:     treat an integer as a bit set and use bitwise ops (& | ^ << >> and the
             n & (n-1) trick) to compute in O(set bits) or O(1) what loops do slower.
WHEN TO USE: flags/subsets packed in an int, parity, powers of two, "count bits",
             XOR tricks (find the unique element). Signal: constraints mention bits,
             subsets up to ~20 elements, or "without extra space".

PROBLEM: count the 1-bits in the binary form of a non-negative integer n (popcount).
  29 = 0b11101 -> 4        0 -> 0        255 -> 8

KEY IDEA (Brian Kernighan): n & (n - 1) clears the LOWEST set bit of n. Subtracting 1
  flips the lowest 1 to 0 and all the 0s below it to 1; AND-ing keeps only the bits
  above, so exactly one set bit disappears per step. Loop until n is 0 and you've
  looped once per set bit — faster than checking all 32/64 positions.
"""


def count_set_bits(n):
    count = 0
    while n > 0:
        n &= n - 1   # drop the lowest set bit
        count += 1
    return count


def scenario_demo():
    """Real-world scenario: count granted permission flags across 10,000 roles."""
    import random
    rng = random.Random(25)
    roles = []
    for _ in range(10_000):
        mask = 0
        for flag in rng.sample(range(64), rng.randint(1, 4)):    # only 1 to 4 flags set per role
            mask |= 1 << flag
        roles.append(mask)

    naive_total, naive_ops = 0, 0
    for mask in roles:                                       # obvious approach: test every bit position
        for bit in range(64):
            naive_ops += 1
            if (mask >> bit) & 1:
                naive_total += 1

    fast_total = sum(count_set_bits(mask) for mask in roles)
    assert fast_total == naive_total                         # same answer
    pattern_ops = fast_total                                 # one loop step per set bit
    assert naive_ops > 15 * pattern_ops
    print(f"measured: flags granted = {fast_total:,} | bit-by-bit tests = {naive_ops:,} | n &= n-1 steps = {pattern_ops:,}")
    return {"roles": len(roles), "flags": fast_total, "naive": naive_ops, "pattern": pattern_ops}


if __name__ == "__main__":
    assert count_set_bits(29) == 4     # 0b11101
    assert count_set_bits(0) == 0      # no bits
    assert count_set_bits(1) == 1      # 0b1
    assert count_set_bits(255) == 8    # 0b11111111
    assert count_set_bits(256) == 1    # 0b100000000, a power of two
    assert count_set_bits(1023) == 10  # ten 1s
    scenario_demo()
    print("Bit Manipulation (Count Set Bits): all asserts passed")

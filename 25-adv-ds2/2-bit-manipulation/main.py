"""
Bit Manipulation (Count Set Bits) — rebuild-it-cold walkthrough.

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


if __name__ == "__main__":
    assert count_set_bits(29) == 4     # 0b11101
    assert count_set_bits(0) == 0      # no bits
    assert count_set_bits(1) == 1      # 0b1
    assert count_set_bits(255) == 8    # 0b11111111
    assert count_set_bits(256) == 1    # 0b100000000, a power of two
    assert count_set_bits(1023) == 10  # ten 1s
    print("Bit Manipulation (Count Set Bits): all asserts passed")

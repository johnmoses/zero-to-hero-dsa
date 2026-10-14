# Advanced Data Structures 2 - Intro Python example
# Bit manipulation example: Counting set bits in an integer

def count_set_bits(n):
    """
    Counts the number of set bits (1s) in the binary representation of an integer
    using Brian Kernighan's algorithm.
    """
    count = 0  # Initialize count of set bits
    while n > 0:
        # The operation n &= (n - 1) unsets the rightmost set bit.
        # For example, if n is 29 (binary 11101), n-1 is 28 (binary 11100).
        # n & (n-1) results in 28 (binary 11100), effectively removing the last set bit.
        # The loop continues until n becomes 0.
        n &= (n - 1)
        count += 1  # Increment the count for each set bit found
    return count

if __name__ == "__main__":
    # Example usage:
    num = 29  # Binary representation of 29 is 11101
    # The function will count the set bits in 29.
    # Let's trace the execution:
    # 1. n = 29 (11101), count = 0
    #    n = 29 & 28 = 28 (11100), count = 1
    # 2. n = 28 (11100), count = 1
    #    n = 28 & 27 = 24 (11000), count = 2
    # 3. n = 24 (11000), count = 2
    #    n = 24 & 23 = 16 (10000), count = 3
    # 4. n = 16 (10000), count = 3
    #    n = 16 & 15 = 0 (00000), count = 4
    # The loop terminates as n is now 0.
    print(f"Number of set bits in {num} is: {count_set_bits(num)}")  # Expected output: 4

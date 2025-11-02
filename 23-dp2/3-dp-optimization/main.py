# DP Optimization - Python example (Space Optimized Fibonacci)

def fib(n):
    # Base cases: fib(0) = 0, fib(1) = 1
    if n <= 1:
        return n
    # Initialize the first two Fibonacci numbers.
    prev, curr = 0, 1
    # Iterate from 2 to n, calculating each Fibonacci number.
    for _ in range(2, n+1):
        # The new 'prev' is the old 'curr', and the new 'curr' is the sum of the old 'prev' and 'curr'.
        prev, curr = curr, prev + curr
    # Return the nth Fibonacci number.
    return curr

if __name__ == "__main__":
    print(fib(10))  # Output: 55
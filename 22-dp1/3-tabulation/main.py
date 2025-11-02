# Tabulation - Python example

def fib(n):
    # Base cases: fib(0) is 0 and fib(1) is 1.
    if n <= 1:
        return n
    
    # Create a "table" (a list in Python) to store the Fibonacci numbers up to n.
    # The size is n+1 to accommodate indices from 0 to n. It's initialized to all zeros.
    dp = [0] * (n + 1)
    
    # Set the known starting value for the sequence. dp[0] is already 0.
    dp[1] = 1

    # Iterate from 2 up to n to fill the rest of the table.
    # This is the "bottom-up" part: we start from the smallest subproblems.
    for i in range(2, n + 1):
        # Each Fibonacci number is the sum of the two preceding ones.
        # We use our table to look up these previous values.
        dp[i] = dp[i-1] + dp[i-2]

    # After the loop, dp[n] holds the nth Fibonacci number.
    return dp[n]

if __name__ == "__main__":
    print(fib(10))  # Output: 55

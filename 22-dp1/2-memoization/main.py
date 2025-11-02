# Memoization - Python example

# The `memo` dictionary is used as a cache to store results of fib(n) that have already been calculated.
# Note: Using a mutable default argument like `{}` can have unintended side effects in Python,
# but it works for this specific memoization example because the cache should persist across calls.
def fib(n, memo={}):
    # If the result for `n` is already in our cache (memo),
    # return it directly without re-calculating. This is the "memoization" step.
    if n in memo:
        return memo[n]
    
    # Base case for the recursion: the first two Fibonacci numbers are 0 and 1.
    if n <= 1:
        return n
        
    # If the result is not in the cache, calculate it by recursively calling fib for the two preceding numbers.
    # Then, store the result in the cache (`memo`) before returning it.
    memo[n] = fib(n-1, memo) + fib(n-2, memo)
    return memo[n]

# This is standard Python practice to ensure the code inside this block
# only runs when the script is executed directly (not when imported as a module).
if __name__ == "__main__":
    # We call the fib function to calculate the 10th Fibonacci number and print the result.
    print(fib(10))  # Output: 55

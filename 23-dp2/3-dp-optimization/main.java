// DP Optimization (rolling variables) — see main.py for the full explanation and the
// PATTERN this teaches (keep only the fixed window of states the recurrence needs).

class DPOptimization {

    static long fib(int n) {
        if (n <= 1) return n;
        long prev = 0, curr = 1;
        for (int i = 2; i <= n; i++) {
            long next = prev + curr; // slide the two-wide window forward
            prev = curr;
            curr = next;
        }
        return curr;
    }

    public static void main(String[] args) {
        assert fib(0) == 0;
        assert fib(1) == 1;
        assert fib(2) == 1;
        assert fib(10) == 55;
        assert fib(20) == 6765;
        assert fib(30) == 832040;
        System.out.println("DP Optimization: all asserts passed");
    }
}

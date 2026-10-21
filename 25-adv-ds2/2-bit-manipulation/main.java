// Bit Manipulation (Count Set Bits) — see main.py for the full explanation and the
// PATTERN this teaches (n & (n-1) clears the lowest set bit each step).

class BitManipulation {

    static int countSetBits(int n) {
        int count = 0;
        while (n != 0) {
            n &= n - 1; // drop the lowest set bit
            count++;
        }
        return count;
    }

    public static void main(String[] args) {
        assert countSetBits(29) == 4;
        assert countSetBits(0) == 0;
        assert countSetBits(1) == 1;
        assert countSetBits(255) == 8;
        assert countSetBits(256) == 1;
        assert countSetBits(1023) == 10;
        System.out.println("Bit Manipulation (Count Set Bits): all asserts passed");
    }
}

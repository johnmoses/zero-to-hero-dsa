// Bit Manipulation (Count Set Bits) — see main.py for the full explanation and the
// PATTERN this teaches (n & (n-1) clears the lowest set bit each step).

#include <iostream>
#include <cassert>

int count_set_bits(unsigned int n) {
    int count = 0;
    while (n != 0) {
        n &= n - 1; // drop the lowest set bit
        count++;
    }
    return count;
}

int main() {
    assert(count_set_bits(29) == 4);
    assert(count_set_bits(0) == 0);
    assert(count_set_bits(1) == 1);
    assert(count_set_bits(255) == 8);
    assert(count_set_bits(256) == 1);
    assert(count_set_bits(1023) == 10);
    std::cout << "Bit Manipulation (Count Set Bits): all asserts passed" << std::endl;
    return 0;
}

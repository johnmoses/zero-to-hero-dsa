// Note: This code uses C++11 features (like range-based for loops, auto, and initializer lists).
// You must compile it with a C++11 or newer standard.
// For example, using g++:
// g++ -std=c++11 main.cpp -o main


// Helper function to print sets for better readability
#include <iostream>
#include <unordered_set>

template<typename T>
void print_set(const std::unordered_set<T>& s, const std::string& name) {
    std::cout << name << ": { ";
    for (const auto& elem : s) {
        std::cout << elem << " ";
    }
    std::cout << "}" << std::endl;
}

int main() {
    // 1. Create a new hash set
    std::unordered_set<std::string> fruits;

    // 2. Add elements to the set
    // The insert() operation has an average time complexity of O(1).
    fruits.insert("apple");
    fruits.insert("banana");
    fruits.insert("orange");

    print_set(fruits, "Set after adding initial fruits");

    // 3. Adding a duplicate element
    // insert() returns a pair; the .second element is a bool indicating success.
    auto result = fruits.insert("apple");
    std::cout << "Was 'apple' inserted again? " << (result.second ? "No, it was a duplicate." : "Yes") << std::endl;
    print_set(fruits, "Set after trying to add a duplicate 'apple'");

    // 4. Check if an element exists in the set
    // The count() method has an average time complexity of O(1).
    std::cout << "\nDoes the set contain 'banana'? " << (fruits.count("banana") ? "Yes" : "No") << std::endl;
    std::cout << "Does the set contain 'grape'? " << (fruits.count("grape") ? "Yes" : "No") << std::endl;

    // 5. Remove an element from the set
    // The erase() operation has an average time complexity of O(1).
    fruits.erase("orange");
    print_set(fruits, "\nSet after removing 'orange'");

    // 6. Get the size of the set
    // The size() method has a time complexity of O(1).
    std::cout << "\nThe number of elements in the set is: " << fruits.size() << std::endl;

    // 7. Set operations
    std::unordered_set<int> setA = {1, 2, 3, 4};
    std::unordered_set<int> setB = {3, 4, 5, 6};
    print_set(setA, "\nSet A");
    print_set(setB, "Set B");

    // Union
    std::unordered_set<int> unionSet = setA;
    unionSet.insert(setB.begin(), setB.end());
    print_set(unionSet, "Union of A and B");

    // Intersection
    std::unordered_set<int> intersectionSet;
    for (const auto& elem : setA) {
        if (setB.count(elem)) {
            intersectionSet.insert(elem);
        }
    }
    print_set(intersectionSet, "Intersection of A and B");

    // Difference (A - B)
    std::unordered_set<int> differenceSet;
    for (const auto& elem : setA) {
        if (!setB.count(elem)) {
            differenceSet.insert(elem);
        }
    }
    print_set(differenceSet, "Difference of A and B (A - B)");

    return 0;
}

import java.util.HashSet;
import java.util.Set;

class HashSetUsage {
    public static void main(String[] args) {
        // 1. Create a new hash set
        Set<String> fruits = new HashSet<>();

        // 2. Add elements to the set
        // The add() operation has an average time complexity of O(1).
        fruits.add("apple");
        fruits.add("banana");
        fruits.add("orange");

        System.out.println("Set after adding initial fruits: " + fruits);

        // 3. Adding a duplicate element
        // The add() method returns false if the element is already present.
        boolean isAdded = fruits.add("apple");
        System.out.println("Was 'apple' added again? " + isAdded);
        System.out.println("Set after adding a duplicate 'apple': " + fruits);

        // 4. Check if an element exists in the set
        // The contains() method has an average time complexity of O(1).
        System.out.println("\nDoes the set contain 'banana'? " + fruits.contains("banana"));
        System.out.println("Does the set contain 'grape'? " + fruits.contains("grape"));

        // 5. Remove an element from the set
        // The remove() operation has an average time complexity of O(1).
        fruits.remove("orange");
        System.out.println("\nSet after removing 'orange': " + fruits);

        // 6. Get the size of the set
        // The size() method has a time complexity of O(1).
        System.out.println("\nThe number of elements in the set is: " + fruits.size());

        // 7. Set operations
        Set<Integer> setA = new HashSet<>(Set.of(1, 2, 3, 4));
        Set<Integer> setB = new HashSet<>(Set.of(3, 4, 5, 6));
        System.out.println("\nSet A: " + setA);
        System.out.println("Set B: " + setB);

        // Union
        Set<Integer> unionSet = new HashSet<>(setA);
        unionSet.addAll(setB);
        System.out.println("Union of A and B: " + unionSet);

        // Intersection
        Set<Integer> intersectionSet = new HashSet<>(setA);
        intersectionSet.retainAll(setB);
        System.out.println("Intersection of A and B: " + intersectionSet);

        // Difference
        Set<Integer> differenceSet = new HashSet<>(setA);
        differenceSet.removeAll(setB);
        System.out.println("Difference of A and B (A - B): " + differenceSet);
    }
}

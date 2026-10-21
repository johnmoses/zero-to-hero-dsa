// Divide & Conquer (Merge Sort) — see main.py for the full explanation and the
// PATTERN this teaches (split in half, solve each, merge the sorted halves).

import java.util.Arrays;

class DivideAndConquer {

    static int[] mergeSort(int[] arr) {
        if (arr.length <= 1) return arr.clone();
        int mid = arr.length / 2;
        int[] left = mergeSort(Arrays.copyOfRange(arr, 0, mid));
        int[] right = mergeSort(Arrays.copyOfRange(arr, mid, arr.length));
        return merge(left, right);
    }

    private static int[] merge(int[] left, int[] right) {
        int[] merged = new int[left.length + right.length];
        int i = 0, j = 0, k = 0;
        while (i < left.length && j < right.length) {
            if (left[i] <= right[j]) merged[k++] = left[i++]; // <= keeps stable
            else merged[k++] = right[j++];
        }
        while (i < left.length) merged[k++] = left[i++];
        while (j < right.length) merged[k++] = right[j++];
        return merged;
    }

    public static void main(String[] args) {
        assert Arrays.equals(mergeSort(new int[]{38, 27, 43, 3, 9, 82, 10}), new int[]{3, 9, 10, 27, 38, 43, 82});
        assert Arrays.equals(mergeSort(new int[]{}), new int[]{});
        assert Arrays.equals(mergeSort(new int[]{1}), new int[]{1});
        assert Arrays.equals(mergeSort(new int[]{2, 1}), new int[]{1, 2});
        assert Arrays.equals(mergeSort(new int[]{5, 5, 5}), new int[]{5, 5, 5});
        assert Arrays.equals(mergeSort(new int[]{3, 2, 1}), new int[]{1, 2, 3});
        assert Arrays.equals(mergeSort(new int[]{-1, 4, -3, 0}), new int[]{-3, -1, 0, 4});
        System.out.println("Divide & Conquer (Merge Sort): all asserts passed");
    }
}

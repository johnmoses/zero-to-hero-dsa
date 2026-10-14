# Interval Algorithms - Python example (Merge Intervals)

def merge_intervals(intervals):
    """
    Merges overlapping intervals from a list of intervals.
    """
    if not intervals:
        return []

    # Sort the intervals based on their starting point.
    # This is a crucial step to ensure that we can process intervals in order.
    intervals.sort(key=lambda x: x[0])
    
    # Initialize the list of merged intervals with the first interval.
    merged = [intervals[0]]

    # Iterate through the rest of the intervals.
    for current in intervals[1:]:
        last = merged[-1]  # Get the last interval in the merged list.
        
        # Check if the current interval overlaps with the last merged interval.
        # Overlap occurs if the start of the current interval is less than or equal to the end of the last merged interval.
        if current[0] <= last[1]:
            # If they overlap, merge them by updating the end of the last interval.
            # The new end is the maximum of the ends of the two overlapping intervals.
            merged[-1] = (last[0], max(last[1], current[1]))
        else:
            # If there is no overlap, the current interval is a new, separate interval.
            merged.append(current)

    return merged

if __name__ == "__main__":
    intervals = [(1,3), (2,6), (8,10), (15,18)]
    # Expected output after merging: [(1, 6), (8, 10), (15, 18)]
    # Let's trace the execution:
    # 1. The intervals are sorted (they are already sorted in this case).
    # 2. 'merged' is initialized with the first interval: [(1, 3)]
    # 3. The next interval (2, 6) is considered. Since 2 <= 3, it overlaps.
    #    The merged interval is updated to (1, max(3, 6)), which is (1, 6). 'merged' is now [(1, 6)].
    # 4. The next interval (8, 10) is considered. Since 8 > 6, there is no overlap.
    #    (8, 10) is added to 'merged'. 'merged' is now [(1, 6), (8, 10)].
    # 5. The final interval (15, 18) is considered. Since 15 > 10, there is no overlap.
    #    (15, 18) is added to 'merged'. 'merged' is now [(1, 6), (8, 10), (15, 18)].
    print(f"Original intervals: {intervals}")
    print(f"Merged intervals: {merge_intervals(intervals)}")

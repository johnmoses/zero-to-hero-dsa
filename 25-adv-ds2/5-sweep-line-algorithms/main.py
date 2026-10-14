# Sweep Line Algorithms - Python example (Counting overlapping intervals)

def count_overlaps(intervals):
    """
    Counts the maximum number of overlapping intervals using a sweep-line algorithm.
    """
    # Create a list of events. Each interval contributes a start and an end event.
    events = []
    for start, end in intervals:
        # A start event is marked with +1
        events.append((start, 1))
        # An end event is marked with -1
        events.append((end, -1))

    # Sort the events based on their position (the first element of the tuple).
    # This is the "sweep line" moving from left to right.
    events.sort()

    active = 0  # Keeps track of the number of active intervals at the current position.
    max_overlaps = 0  # Stores the maximum number of overlaps found so far.

    # Sweep through the sorted events.
    for _, event_type in events:
        # When the sweep line hits a start point, active intervals increase.
        # When it hits an end point, active intervals decrease.
        active += event_type
        # Update the maximum number of overlaps if the current number of active intervals is greater.
        max_overlaps = max(max_overlaps, active)

    return max_overlaps

if __name__ == "__main__":
    # Example where the maximum overlap is 3.
    intervals = [(1, 4), (2, 5), (3, 6)]
    # Let's trace the events:
    # Events list will be: [(1, 1), (4, -1), (2, 1), (5, -1), (3, 1), (6, -1)]
    # After sorting, it becomes: [(1, 1), (2, 1), (3, 1), (4, -1), (5, -1), (6, -1)]
    #
    # Now, we sweep through the sorted events:
    # 1. At position 1, a new interval starts (+1). active = 1. max_overlaps = 1.
    # 2. At position 2, another interval starts (+1). active = 2. max_overlaps = 2.
    # 3. At position 3, a third interval starts (+1). active = 3. max_overlaps = 3.
    # 4. At position 4, an interval ends (-1). active = 2. max_overlaps remains 3.
    # 5. At position 5, an interval ends (-1). active = 1. max_overlaps remains 3.
    # 6. At position 6, the last interval ends (-1). active = 0. max_overlaps remains 3.
    
    print(f"Intervals: {intervals}")
    print(f"Maximum number of overlapping intervals: {count_overlaps(intervals)}")  # Output: 3

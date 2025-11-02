def largest_rectangle_area(heights):
    # The stack will store indices of the `heights` array.
    # We maintain a "monotonic stack" where the heights of the bars at these indices are always increasing.
    stack = []
    max_area = 0

    # We append a 0 to the end of the heights list. This is a "sentinel" value.
    # It ensures that all bars still in the stack at the end are processed. When the loop
    # reaches this 0, it's guaranteed to be smaller than any remaining bars in the stack,
    # forcing them to be popped and their potential areas to be calculated.
    heights.append(0)

    for i, h in enumerate(heights):
        # This is the core logic. We process the stack as long as it's not empty
        # and the height of the bar at the index on top of the stack is greater than the current height `h`.
        while stack and heights[stack[-1]] > h:
            # When we find a bar `h` that is shorter than the one at stack[-1],
            # it means the bar at stack[-1] can't extend any further to the right.
            # So, we can calculate the area of the rectangle with the height of the bar at stack[-1].

            # Pop the index, and use it to get the height of the bar that will form our rectangle.
            height = heights[stack.pop()]

            # Calculate the width. The right boundary is the current index `i`.
            # The left boundary is the index of the element that is now at the top of the stack.
            # If the stack is empty after popping, it means the popped bar was the shortest one
            # encountered so far, so its rectangle can extend all the way to the left edge (index 0).
            width = i if not stack else i - stack[-1] - 1

            # Update the maximum area found so far.
            max_area = max(max_area, height * width)

        # Finally, append the current bar's index to the stack. This maintains the
        # monotonic (increasing height) property.
        stack.append(i)
    
    # The input list `heights` is modified by appending a 0. 
    # For this function's purpose, it doesn't affect the result, but it's a side effect to be aware of.
    return max_area

heights = [2,1,5,6,2,3]
print("Largest rectangle area:", largest_rectangle_area(heights))
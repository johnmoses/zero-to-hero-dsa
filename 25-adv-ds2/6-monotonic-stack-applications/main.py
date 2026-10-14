# Monotonic Stack - Python example (Next Greater Element)

def next_greater_elements(nums):
    """
    Finds the next greater element for each element in an array using a monotonic stack.
    For each element, it finds the first element to its right that is greater.
    """
    # Initialize the result array with -1. If no greater element is found, it remains -1.
    result = [-1] * len(nums)
    # The stack will store indices of the numbers. It will be kept in a monotonically
    # decreasing order based on the values at those indices in the `nums` array.
    stack = []

    # Iterate through the input array with both index and value.
    for i, num in enumerate(nums):
        # The while loop runs as long as the stack is not empty and the current number
        # is greater than the number corresponding to the index at the top of the stack.
        while stack and nums[stack[-1]] < num:
            # If the current number is greater, it means we have found the "next greater element"
            # for the element whose index is at the top of the stack.
            idx = stack.pop()
            result[idx] = num
        
        # Push the current index onto the stack. This maintains the monotonic property.
        # The stack always holds indices of elements for which we haven't found a next greater element yet.
        stack.append(i)

    # Any indices left in the stack at the end have no greater element to their right,
    # so their corresponding result value remains -1.
    return result

if __name__ == "__main__":
    nums = [2, 1, 2, 4, 3]
    # Let's trace the execution:
    #
    # i=0, num=2: stack is empty. Push 0. stack: [0]
    # i=1, num=1: nums[stack[-1]] (which is nums[0]=2) is not < 1. Push 1. stack: [0, 1]
    # i=2, num=2: nums[stack[-1]] (nums[1]=1) < 2. Pop 1. result[1] = 2.
    #             Now stack is [0]. nums[0]=2 is not < 2. Push 2. stack: [0, 2]
    # i=3, num=4: nums[stack[-1]] (nums[2]=2) < 4. Pop 2. result[2] = 4.
    #             Now stack is [0]. nums[0]=2 < 4. Pop 0. result[0] = 4.
    #             Stack is empty. Push 3. stack: [3]
    # i=4, num=3: nums[stack[-1]] (nums[3]=4) is not < 3. Push 4. stack: [3, 4]
    #
    # Loop ends. Indices 3 and 4 are left in the stack, so their results remain -1.
    # Final result: [4, 2, 4, -1, -1]
    
    print(f"Original array: {nums}")
    print(f"Next greater elements: {next_greater_elements(nums)}")  # Output: [4, 2, 4, -1, -1]

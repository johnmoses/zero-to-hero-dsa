# Monotonic Queue - Python Example

from collections import deque

def max_sliding_window(nums, k):
    dq = deque()
    result = []

    for i, num in enumerate(nums):
        # Remove elements from the back of the deque that are smaller than the current number
        while dq and nums[dq[-1]] < num:
            dq.pop()
        dq.append(i)

        # Remove the first element if it's outside the current window
        if dq[0] == i - k:
            dq.popleft()

        # If the window is full, append the maximum (at the front of the deque) to the result
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result

nums = [1,3,-1,-3,5,3,6,7]
k = 3
print("Sliding window maximum:", max_sliding_window(nums, k))
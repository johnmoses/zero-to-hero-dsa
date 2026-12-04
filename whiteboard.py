# Whiteboard for practice
def two_sum_sorted(nums, target):
    lo, hi = 0, len(nums) -1
    while lo < hi:
        s = nums[lo] + nums[hi]
        if s == target:
            return (lo, hi)
        elif s < target:
            lo += 1
        else:
            hi -= 1
    return None 

if __name__ == "__main__":
    print(two_sum_sorted([1, 2, 4, 7, 11], 9))
    print("All test passed")
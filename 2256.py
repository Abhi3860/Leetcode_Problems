class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        prefix = 0
        best = float('inf')
        idx = 0
        for i in range(n):
            prefix += nums[i]
            left = prefix // (i + 1)
            right = (total - prefix) // (n - i - 1) if i < n - 1 else 0
            diff = abs(left - right)
            if diff < best:
                best = diff
                idx = i
        return idx
from collections import Counter

class Solution:
    def unequalTriplets(self, nums: List[int]) -> int:
        counts = list(Counter(nums).values())
        total = len(nums)
        result = 0
        prefix = 0
        for c in counts:
            result += prefix * c * (total - prefix - c)
            prefix += c
        return result
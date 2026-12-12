class Solution:
    def averageValue(self, nums: List[int]) -> int:
        vals = [x for x in nums if x % 2 == 0 and x % 3 == 0]
        return sum(vals) // len(vals) if vals else 0
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        a = {}
        for idx, num in enumerate(nums):
            if num in a:
                return [a[num],idx]
            a[target-num] = idx
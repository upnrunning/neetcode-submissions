class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums_sorted = sorted(nums)
        result = []
        for i in range(len(nums_sorted) - 2):
            if i > 0 and nums_sorted[i] == nums_sorted[i - 1]:
                continue
            target = -nums_sorted[i]
            j = i + 1
            k = len(nums_sorted) - 1
            while j < k:
                sum_pair = nums_sorted[j] + nums_sorted[k]
                if sum_pair < target:
                    j += 1
                elif sum_pair > target:
                    k -= 1
                else:
                    result.append([nums_sorted[i], nums_sorted[j], nums_sorted[k]])
                    j += 1
                    k -= 1
                    while j < k and nums_sorted[j] == nums_sorted[j - 1]:
                        j += 1
                    while j < k and nums_sorted[k] == nums_sorted[k + 1]:
                        k -= 1
        return result
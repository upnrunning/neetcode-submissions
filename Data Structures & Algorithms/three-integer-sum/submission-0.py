# [-4, -4, -1, -1, 0, 0, 0 ,0, 1, 1, 1, 2]
# [0, 0, 0, 0, 0, 0, 0]
# nums[k] = - (nums[i] + nums[j])
# nums[i] + nums[j] = -nums[k]
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums_sorted = sorted(nums) # nlogn
        result = []
        i = 0
        for i in range(len(nums_sorted) - 2):
            if i > 0 and nums_sorted[i] == nums_sorted[i - 1]:
                continue
            target = -nums_sorted[i]
            j = i + 1
            k = len(nums_sorted) - 1
            while k > j:
                sum_pair = nums_sorted[k] + nums_sorted[j]
                if sum_pair == target:
                    result.append([nums_sorted[i], nums_sorted[j], nums_sorted[k]])
                    while k > 0 and nums_sorted[k] == nums_sorted[k - 1]:
                        k -= 1
                    while j < len(nums) - 1 and nums_sorted[j] == nums_sorted[j + 1]:
                        j += 1
                if sum_pair > target:
                    k -= 1
                else:
                    j += 1
        return result

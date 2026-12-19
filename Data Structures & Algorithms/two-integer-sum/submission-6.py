class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            dif = target - num
            if dif in seen:
                j = seen[dif]
                return [j, i] if j < i else [i, j]
            seen[num] = i
        return None

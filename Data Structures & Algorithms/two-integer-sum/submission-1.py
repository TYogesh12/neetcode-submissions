class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        count = {}
        for i, v in enumerate(nums):
            t_num = target - v
            if t_num in count:
                return [count[t_num], i]
            count[v] = i
        return []
            

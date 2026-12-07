class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        count = {}
        for i, v in enumerate(nums):
            count[v] = i
        for i, v in enumerate(nums):
            t_num = target - v
            if t_num in count and count[t_num] != i:
                return [i, count[t_num]]
        return []
            

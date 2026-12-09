class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq_arr = [[] for i in range(len(nums)+1)]
        for i in nums:
            count[i] = 1 + count.get(i, 0)
        for n , v in count.items():
            freq_arr[v].append(n)
        
        result = []
        for i in range(len(freq_arr) -1, 0, -1):
            for num in freq_arr[i]:
                result.append(num)
                if len(result) == k:
                    return result
                
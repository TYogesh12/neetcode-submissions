class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        table = defaultdict(list)
        for i in strs:
            count = 26 *[0]
            for s in i:
                count[ord(s) - ord('a')] += 1
            table[tuple(count)].append(i)
        return list(table.values())
               
         
                
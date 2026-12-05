class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = [[] for i in range(len(nums) + 1)]

        hashmap = defaultdict(int)

        res = []

        for i in nums: 
            hashmap[i] += 1

        for val, occur in hashmap.items():
                count[occur].append(val)
        
        for i in range(len(count)-1, 0, -1):
            for n in count[i]:
                res.append(n)
            if len(res) == k: 
                return res



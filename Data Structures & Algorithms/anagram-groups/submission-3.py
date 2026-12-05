class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        hashmap = defaultdict(list)
        res = []

        def characterize(s): #-> integer representing position in count
            return ord(s) - ord("a")
            
        for i in strs: 
            count = [0] * 26
            for c in i: 
                count[characterize(c)] += 1
            hashmap[tuple(count)].append(i)

        for k, v in hashmap.items():
            res.append(v) 

        return res


            



        
        

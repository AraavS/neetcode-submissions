class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #create a hashmap to store number with occurences using Counter
        #sort the hashmap in descending order, convert to list to index first k items

        numsMap = defaultdict(int)
        #numsMap = Counter(nums)
        for elem in nums:
            numsMap[elem] = 1 + numsMap.get(elem, 0)
        sorted_dict = dict(sorted(numsMap.items(), key=lambda item: item[1], reverse=True))
        return list(sorted_dict.keys())[:k]
    

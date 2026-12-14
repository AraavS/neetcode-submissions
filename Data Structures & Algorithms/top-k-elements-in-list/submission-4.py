class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #create a hashmap to store number with occurences, iterating over nums
        #sort the hashmap in descending order, convert to list to index first k items

        numsMap = defaultdict(int)
        mostFreqElems = []
        numsMap = Counter(nums)
        sorted_dict = dict(sorted(numsMap.items(), key=lambda item: item[1], reverse=True))
        return list(sorted_dict.keys())[:k]
    

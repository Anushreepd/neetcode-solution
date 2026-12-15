class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for i in nums:
            count[i] = count.get(i,0)+ 1

        sortedData = sorted(
            count,
            key= count.get,
            reverse = True
        )

        return sortedData[:k]
        
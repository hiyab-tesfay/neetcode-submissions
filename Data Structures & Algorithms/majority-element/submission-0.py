class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = Counter(nums)
        return heapq.nlargest(1, count, key=count.get)[0]
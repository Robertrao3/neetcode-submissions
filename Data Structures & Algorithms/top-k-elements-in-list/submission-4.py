class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq_bucket = [[] for _ in range(len(nums) + 1)]

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        
        for num, freq in count.items():
            freq_bucket[freq].append(num)
        
        res = []

        for i in range(len(freq_bucket) -1, 0, -1):
            for n in freq_bucket[i]:
                res.append(n)
                if len(res) == k:
                    return res





        
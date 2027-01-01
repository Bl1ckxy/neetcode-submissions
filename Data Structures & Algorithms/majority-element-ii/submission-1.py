class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
            h = Counter(nums)
            ans = []
            for i in h.keys():
                if h[i]>len(nums)//3:
                    ans.append(i)
            return ans
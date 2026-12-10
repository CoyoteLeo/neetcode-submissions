class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        ans = set()
        for i in range(len(nums)-2):
            remain = 0 - nums[i]
            l = i + 1
            r = len(nums) - 1
            while l < r:
                cur = nums[l] + nums[r]
                if cur == remain:
                    ans.add((nums[i], nums[l], nums[r]))
                    l += 1
                elif cur < remain:
                    l += 1
                else:
                    r -= 1
        return list(ans)



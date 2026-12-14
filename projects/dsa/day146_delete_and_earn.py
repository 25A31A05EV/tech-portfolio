
class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        if not nums:
            return 0

        points = [0] * (max(nums) + 1)

        for num in nums:
            points[num] += num

        prev2 = 0
        prev1 = 0

        for current in points:
            take = prev2 + current
            skip = prev1

            best = max(take, skip)

            prev2 = prev1
            prev1 = best

        return prev1

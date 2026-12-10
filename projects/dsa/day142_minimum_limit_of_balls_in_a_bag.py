
class Solution:
    def minimumSize(self, nums: list[int], maxOperations: int) -> int:
        left = 1
        right = max(nums)
        answer = right

        while left <= right:
            mid = left + (right - left) // 2

            operations = 0

            for balls in nums:
                operations += (balls - 1) // mid

            if operations <= maxOperations:
                answer = mid
                right = mid - 1
            else:
                left = mid + 1

        return answer
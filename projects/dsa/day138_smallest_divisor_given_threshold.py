class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        left = 1
        right = max(nums)

        while left <= right:
            mid = left + (right - left) // 2

            total = sum((num + mid - 1) // mid for num in nums)

            if total <= threshold:
                right = mid - 1
            else:
                left = mid + 1

        return left

class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        left = max(nums)
        right = sum(nums)
        answer = right

        while left <= right:
            mid = left + (right - left) // 2

            subarrays = 1
            current_sum = 0

            for num in nums:
                if current_sum + num <= mid:
                    current_sum += num
                else:
                    subarrays += 1
                    current_sum = num

            if subarrays <= k:
                answer = mid
                right = mid - 1
            else:
                left = mid + 1

        return answer

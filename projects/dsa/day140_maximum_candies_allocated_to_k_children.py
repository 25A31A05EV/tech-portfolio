class Solution:
    def maximumCandies(self, candies: list[int], k: int) -> int:
        left = 1
        right = max(candies)
        answer = 0

        while left <= right:
            mid = left + (right - left) // 2

            children = sum(pile // mid for pile in candies)

            if children >= k:
                answer = mid
                left = mid + 1
            else:
                right = mid - 1

        return answer
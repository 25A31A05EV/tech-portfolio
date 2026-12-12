
from functools import lru_cache


class Solution:
    def mincostTickets(
        self, days: list[int], costs: list[int]
    ) -> int:

        n = len(days)

        @lru_cache(None)
        def dp(i: int) -> int:
            if i >= n:
                return 0

            one_day = costs[0] + dp(i + 1)

            j = i
            while j < n and days[j] < days[i] + 7:
                j += 1

            seven_days = costs[1] + dp(j)

            j = i
            while j < n and days[j] < days[i] + 30:
                j += 1

            thirty_days = costs[2] + dp(j)

            return min(one_day, seven_days, thirty_days)

        return dp(0)

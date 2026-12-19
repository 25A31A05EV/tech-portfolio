
from bisect import bisect_left


class Solution:
    def maxEnvelopes(self, envelopes: list[list[int]]) -> int:
        envelopes.sort(key=lambda x: (x[0], -x[1]))

        tails = []

        for width, height in envelopes:
            index = bisect_left(tails, height)

            if index == len(tails):
                tails.append(height)
            else:
                tails[index] = height

        return len(tails)

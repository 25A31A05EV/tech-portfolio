
from functools import lru_cache


class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        words = set(wordDict)
        max_len = max(map(len, words), default=0)

        @lru_cache(None)
        def dfs(start: int) -> list[str]:
            if start == len(s):
                return [""]

            sentences = []

            for end in range(start + 1, min(start + max_len, len(s)) + 1):
                word = s[start:end]

                if word in words:
                    remaining = dfs(end)

                    for suffix in remaining:
                        if suffix:
                            sentences.append(word + " " + suffix)
                        else:
                            sentences.append(word)

            return sentences

        return dfs(0)

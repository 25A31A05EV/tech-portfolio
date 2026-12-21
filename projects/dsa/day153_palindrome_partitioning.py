
class Solution:
    def partition(self, s: str) -> list[list[str]]:
        n = len(s)

        # Precompute palindrome information
        is_pal = [[False] * n for _ in range(n)]

        for end in range(n):
            for start in range(end + 1):
                if s[start] == s[end] and (
                    end - start <= 2 or is_pal[start + 1][end - 1]
                ):
                    is_pal[start][end] = True

        result = []
        path = []

        def backtrack(start):
            if start == n:
                result.append(path.copy())
                return

            for end in range(start, n):
                if is_pal[start][end]:
                    path.append(s[start:end + 1])

                    backtrack(end + 1)

                    path.pop()

        backtrack(0)
        return result

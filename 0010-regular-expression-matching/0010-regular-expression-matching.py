class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        dp = {}
        def solve(i, j):
            if (i,j) in dp:
                return dp[(i,j)]

            if j == len(p):
                return i == len(s)

            beforeMatch = i < len(s) and (s[i] == p[j] or p[j] == ".")

            if j+1 < len(p) and p[j+1] == "*":
                noTake = solve(i, j+2)
                take = beforeMatch and solve(i+1, j)

                dp[(i,j)] = noTake or take

            elif beforeMatch:
                dp[(i,j)] = solve(i+1, j+1)
            else:
                dp[(i,j)] = False

            return dp[(i,j)]

        return solve(0,0)
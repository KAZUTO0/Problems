class Solution:
    def shortestToChar(self, s: str, c: str) -> List[int]:
        positions = []
        for i in range(len(s)):
            if s[i] == c:
                positions.append(i)
        ans = []
        for i in range(len(s)):
            ans.append(min(abs(i - j) for j in positions))
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
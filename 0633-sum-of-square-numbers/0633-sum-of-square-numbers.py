class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        x={abs(c-(i**2)) for i in range(int(c**0.5)+1)}
        for i in range(int(c**0.5)+1):
            if i**2 in x:
                return True
        return False


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
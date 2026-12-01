class Solution:
    def diStringMatch(self, s: str) -> list[int]:
        ans=[]
        a,b=0,len(s)
        for i in s:
            if i=='D':
                ans.append(b)
                b-=1
            else:
                ans.append(a)
                a+=1
        ans.append(a)
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
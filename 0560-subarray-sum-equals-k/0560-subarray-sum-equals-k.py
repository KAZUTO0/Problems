class Solution:
    def subarraySum(self, l: list[int], k: int) -> int:
        # n=len(l)
        # x=[0]*n
        # x[0]=l[0]
        c=0
        # for i in range(n):
        #     x[i]=x[i-1]+l[i]
        # for i in range(n):
        #     for j in range(i,n):
        #         if x[j+1]-x[i]==k:
        #             c+=1
        sm=0
        d={0:1}
        for i in l:
            sm+=i
            # if sm-k in d:
            #     c+=1
            c+=d.get(sm-k,0)
            d[sm]=d.get(sm, 0)+1
        return c

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
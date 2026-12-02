for _ in range(int(input())):    n = int(input())    a = list(map(int, input().split()))    l, r = 0,n-1    ls,rs = 0,0    ans = 0    # a.sort()    while l<=r:        if ls<=rs:            ls+=a[l]            l+=1        else:            rs+=a[r]            r-=1        if ls==rs:            # ans=l+(n-r+1)            # ans=r+(n-l+1)            ans=l+(n-r-1)    # print(ans-1)    print(ans)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
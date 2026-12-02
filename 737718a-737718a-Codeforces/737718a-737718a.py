x=int(input())l=list(map(int, input().split()))i,j=0,len(l)-1s,d=0,0c=0while i<=j:    p=0    if l[i]<l[j]:        p+=l[j]        j-=1    else:        p+=l[i]        i+=1    if c%2==0:        s+=p    else:        d+=p    c+=1print(s,d)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
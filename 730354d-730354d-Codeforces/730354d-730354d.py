for _ in range(int(input())):    a=int(input())    b=input()    x,y=0,0    ans='NO'    for i in b:        if i=='U':            y+=1        elif i=='D':            y-=1        elif i=='R':            x+=1        else:            x-=1        if (x,y)==(1,1):            ans='YES'            break    print(ans)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
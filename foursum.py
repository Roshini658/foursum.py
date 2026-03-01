def foursum(arr,K):  #four sum better code using hashing
    n=len(arr)
    res=[]
    for i in range(n):
        for j in range(i+1,n):
            seen=set()
            for k in range(j+1,n):
                need=K-arr[i]-arr[j]-arr[k]
                if need in seen:
                    quad=sorted([arr[i],arr[j],arr[k],need])
                    if quad not in res:
                        res.append(quad)
                seen.add(arr[k])
    return res
arr=[1,0,-1,0,-2,-2]
K=0
print(foursum(arr,K))

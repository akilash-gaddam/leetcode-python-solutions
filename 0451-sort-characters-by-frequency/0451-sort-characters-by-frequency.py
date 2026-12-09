class Solution:
    def frequencySort(self, s: str) -> str:
        d={}
        for i in s:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        new= sorted(d.items(),key=lambda x:x[1],reverse=True)
        l=""
        for i in range(len(new)):
            l+=new[i][0]* new[i][1]
        return l
        
class Solution(object):
    def countAndSay(self, n):
        """
        :type n: int
        :rtype: str
        """
        s=""
        for i in range(1,n+1):
            if i == 1:
                s+="1"
            else:
                a=""
                l=0
                r=0
                count=0
                while(r<len(s)):
                    
                    if s[l] != s[r]:
                        a+=str(count)+s[l]
                        l=r
                        count=0
                    elif s[l]==s[r]:
                        r+=1
                        count+=1
                a+=str(count)+s[l]
                s=a
        return s        
                        


        
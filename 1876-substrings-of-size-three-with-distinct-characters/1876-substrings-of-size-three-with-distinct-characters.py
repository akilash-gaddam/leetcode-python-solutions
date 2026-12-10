class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        l=0
        r=3
        count=0
        while(r<len(s)+1):
            if len(set(s[l:r])) == 3:
                count+=1
            l+=1
            r+=1
        return count

            
            
        
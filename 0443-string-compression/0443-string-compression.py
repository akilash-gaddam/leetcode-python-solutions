class Solution(object):
    def compress(self, chars):
        """
        :type chars: List[str]
        :rtype: int
        """
        l=0
        r=1
        s=""
        while(r<len(chars)):
            if chars[l]!=chars[r]:
                if r-l == 1:
                    s+=chars[l]
                else:
                    s+=chars[l]+str(r-l)
                l=r
            elif chars[l]==chars[r]:
                r+=1
        if r-l == 1:
            s+=chars[l]
        else:
            s+=chars[l]+str(r-l)
        chars[:]=s
        
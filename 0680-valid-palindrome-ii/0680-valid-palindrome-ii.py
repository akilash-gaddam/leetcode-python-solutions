class Solution(object):
    def validPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        l=0
        count=0
        r=len(s)-1
        while(l<r):
            if s[l] == s[r]:
                l+=1
                r-=1
            elif s[l]!=s[r]:
                if s[l:r] == s[l:r][::-1] or s[l+1:r+1] == s[l+1:r+1][::-1]:
                    count=1
                else:
                    count=2
                break

        if count < 2:
            return True
        return False
        
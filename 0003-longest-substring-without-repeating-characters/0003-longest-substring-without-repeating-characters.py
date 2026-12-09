class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        c=set()
        i=0
        ans=0
        for r in range(len(s)):
            while s[r] in c:
                c.remove(s[i])
                i+=1
            c.add(s[r])
            ans=max(ans,len(c))
        return ans

        
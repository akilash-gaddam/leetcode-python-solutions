class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen={}
        l=0
        count=0
        max_count=0
        for r in range(len(s)):
            if s[r] in seen and seen[s[r]] >=l:
                l=seen[s[r]]+1
            seen[s[r]] = r
            count=r-l+1
            max_count=max(count,max_count)
        return max_count

        
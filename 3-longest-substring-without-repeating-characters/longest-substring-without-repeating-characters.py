class Solution(object):
    def lengthOfLongestSubstring(self, s):
        seen  = set()
        maxlen = 0
        l = 0

        for r in range(len(s)):

            while s[r] in seen:
                seen.remove(s[l])
                l += 1

            seen.add(s[r])
            maxlen = max(maxlen,r - l +1)

        return maxlen




        

        
        
        
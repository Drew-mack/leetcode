
# https://leetcode.com/problems/minimum-window-substring/
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s): return ""
        res = ""
        size_res = len(s)

        count, window = defaultdict(int), defaultdict(int)
        for c in t:
            count[c] += 1        

        seen_chars, needed_chars = 0, len(count)
        l = 0
        for r in range(len(s)):
            c = s[r]
            window[c] += 1

            # Found needed char
            if c in count and window[c] == count[c]:
                seen_chars += 1

            # Found possible substring
            while seen_chars == needed_chars:
                if (r - l + 1) <= size_res:
                    res = s[l:r + 1]
                    size_res = r - l + 1
                    
                window[s[l]] -= 1
                if s[l] in count and window[s[l]] < count[s[l]]:
                    seen_chars -= 1

                l += 1
        return res

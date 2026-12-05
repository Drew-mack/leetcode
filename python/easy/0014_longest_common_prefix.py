
# https://leetcode.com/problems/longest-common-prefix/
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = ""
        word_one = strs[0]
        for i in range(len(strs[0])):
            for word in strs:
                if i >= len(word):
                    return res
                if word[i] != word_one[i]:
                    return res
            res += word_one[i]
        return res

# https://leetcode.com/problems/group-anagrams/
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        seen = defaultdict(list)
        for word in strs:
            key = [0] * 26
            for char in word:
                key[ord(char) - ord('a')] += 1
            seen[tuple(key)].append(word)

        return list(seen.values())
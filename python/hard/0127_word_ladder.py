
# https://leetcode.com/problems/word-ladder/
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        adj = defaultdict(list)
        wordList.append(beginWord)
        
        # build an adj list for each word
        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i + 1:]
                adj[pattern].append(word)

        # now run bfs from the beginning word
        q = deque()
        visited = set()
        visited.add(beginWord)
        q.append(beginWord)
        edges = 1

        while q:
            for i in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return edges

                # adding all of the words neighbors
                for j in range(len(word)):
                    pattern = word[:j] + "*" + word[j + 1:]
                    for nei in adj[pattern]:
                        if nei not in visited:
                            visited.add(nei)
                            q.append(nei)
            edges += 1

        return 0

       

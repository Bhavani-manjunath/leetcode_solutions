from collections import defaultdict

class Solution(object):
    def findLadders(self, beginWord, endWord, wordList):
        wordSet = set(wordList)
        if endWord not in wordSet:
            return []
        
        parents = defaultdict(list)
        level = {beginWord}
        wordSet.discard(beginWord)
        found = False
        
        while level and not found:
            next_level = set()
            for word in level:
                for i in range(len(word)):
                    for c in 'abcdefghijklmnopqrstuvwxyz':
                        next_word = word[:i] + c + word[i+1:]
                        if next_word in wordSet:
                            if next_word == endWord:
                                found = True
                            next_level.add(next_word)
                            parents[next_word].append(word)
            wordSet -= next_level
            level = next_level
            
        if not found:
            return []
            
        res = []
        def dfs(word, path):
            if word == beginWord:
                res.append(path[::-1])
                return
            for p in parents[word]:
                dfs(p, path + [p])
                
        dfs(endWord, [endWord])
        return res

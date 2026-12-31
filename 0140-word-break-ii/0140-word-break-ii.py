class Solution(object):
    def wordBreak(self, s, wordDict):
        word_set = set(wordDict)
        memo = {}
        
        def dfs(start):
            if start in memo:
                return memo[start]
            if start == len(s):
                return [""]
                
            sentences = []
            for end in range(start + 1, len(s) + 1):
                word = s[start:end]
                if word in word_set:
                    for sub_sentence in dfs(end):
                        if sub_sentence:
                            sentences.append(word + " " + sub_sentence)
                        else:
                            sentences.append(word)
                            
            memo[start] = sentences
            return sentences
            
        return dfs(0)

class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False
    
    def addWord(self, word):
        curr = self
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        
        curr.endOfWord = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        ROW, COLUMN = len(board), len(board[0])
        res, visited = set(), set()
        
        root = TrieNode()
        for word in words:
            root.addWord(word)

        def dfs(r, c, word, curr):
            if (r < 0 or c < 0 or 
                r >= ROW or c >= COLUMN or
                (r, c) in visited or
                board[r][c] not in curr.children):
                return 

            visited.add((r,c))
            curr = curr.children[board[r][c]]
            word += board[r][c]
            if curr.endOfWord:
                res.add(word)

            dfs(r+1, c, word, curr)
            dfs(r-1, c, word, curr)
            dfs(r, c+1, word, curr)
            dfs(r, c-1, word, curr)
            visited.remove((r,c))

        for r in range(ROW):
            for c in range(COLUMN):
                dfs(r,c, "", root)
        
        return list(res)
class TrieNode:
    def __init__(self):
        self.children = {} 
        self.last_word = False


class PrefixTree:

    def __init__(self):
        self.root = TrieNode() 

    def insert(self, word: str) -> None:
        cur = self.root 

        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode() 
            cur = cur.children[c] 
        cur.last_word = True 



    def search(self, word: str) -> bool:
        cur = self.root 

        for c in word:
            if c not in cur.children:
                return False 
            cur = cur.children[c] 

        return cur.last_word 
        

    def startsWith(self, prefix: str) -> bool:
        cur = self.root 

        for c in prefix:
            if c not in cur.children: 
                return False 

            cur = cur.children[c] 

        return True 
        
        
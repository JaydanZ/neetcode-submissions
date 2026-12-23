class PrefixTree:
    # what is a prefix tree?
    # a tree data structure used to efficiently store and retrieve keys in a set of strings
    # the prefix tree will initially start with a empty dict
    # the prefix tree is made up of dicts in dicts
    # i.e. {d: {u: {m: {p: {.:.}}}}}
    
    # to insert:
    # we can loop through the given string
    # we check if the letter exists in the current level of the dict
    # if not, insert a new dict with the letter as the key
    # then change our pointer to now look at the new dict level (where we just inserted)
    # continue this till we reach the end of the string
    # at the end, insert a new dict with this key and value (.:.)

    def __init__(self):
        # Initializes the prefix tree object
        self.prefixTree = {}

    def insert(self, word: str) -> None:
        # inserts the string word into the prefix tree
        curLevel = self.prefixTree
        for c in word:
            if c not in curLevel:
                curLevel[c] = {}
            curLevel = curLevel[c]
        curLevel["."] = "."
        

    def search(self, word: str) -> bool:
        # returns true if the string word is in the prefix tree (i.e. was inserted before) and false otherwise
        curLevel = self.prefixTree
        for c in word:
            if c in curLevel:
                curLevel = curLevel[c]
            else:
                return False

        return True if "." in curLevel else False

    def startsWith(self, prefix: str) -> bool:
        curLevel = self.prefixTree
        for c in prefix:
            if c in curLevel:
                curLevel = curLevel[c]
            else:
                return False
        return True
        # returns true if there is a previously inserted string word that has the prefix {prefix}, and false otherwise
        
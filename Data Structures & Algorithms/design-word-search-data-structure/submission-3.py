class WordDictionary:
    # Design a data structure that supports adding new words and searching for existing words
    # 1 <= word.length <= 25
    # word in addWord will always be lowercase
    # word in search can contain "." character and lowercase chars
    # There will be at most 2 dots in word for search queries
    # At most 10,000 calls will be made to addWord and search
    # we need to use a efficient data structure to hold the words
    # which is why we will use a Trie (or prefix tree)
    # it will contain a dict of dicts (i.e. {d: {u: {m: {p: {#:#}}}}}})
    # since . can exist in the word, we will use # as our end char to mark the end of a word
    # bool search(word) Returns true if there is any string in the data structure that matches word or false otherwise. word may contain dots '.' where dots can be matched with any letter
    # if the search char is ., we have to loop through all possible chars at our current level and check if any of them have the next char in word

    def __init__(self):
        # initialize the data structure to store the words
        self.prefixTree = {}

    def addWord(self, word: str) -> None:
        # insert a word into the data structure
        curLevel = self.prefixTree

        for c in word:
            if c not in curLevel:
                curLevel[c] = {}
            curLevel = curLevel[c]
        # insert our end char
        curLevel["#"] = "#"

    def search(self, word: str) -> bool:
        # return True if the word exists in the data struct, otherwise return False
        
        def dfs(j, node):
            curLevel = node

            for i in range(j, len(word)):
                c = word[i]
                if c == ".":
                    # wildcard
                    for key, child in curLevel.items():
                        if key == "#":
                            continue
                        if dfs(i + 1, child):
                            return True
                    return False
                else:
                    if c not in curLevel:
                        return False
                    curLevel = curLevel[c]
            return True if "#" in curLevel else False
        
        return dfs(0, self.prefixTree)

    # Insert: time: o(n) space: o(n + t)
    # search: time: o(n) space: o(n + t)

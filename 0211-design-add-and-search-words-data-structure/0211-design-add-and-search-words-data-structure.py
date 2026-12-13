class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        node.is_end = True

    def search(self, word: str) -> bool:

        def dfs(node, idx):
            # 모든 문자를 탐색한 경우
            if idx == len(word):
                return node.is_end

            char = word[idx]

            # 와일드카드인 경우: 모든 자식 노드 탐색
            if char == ".":
                for child in node.children.values():
                    if dfs(child, idx + 1):
                        return True

                return False

            # 일반 문자인 경우
            if char not in node.children:
                return False

            return dfs(node.children[char], idx + 1)

        return dfs(self.root, 0)

# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)
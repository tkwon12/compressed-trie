from trie import Trie

trie = Trie()

# insert words
trie.insert("cat", 1)
trie.insert("car", 2)
trie.insert("dog", 3)

print("Trie structure:")
trie.dump()

print("\nSearch results:")
trie.search("cat")
trie.search("car")
trie.search("dog")

print("\nDelete 'car'")
trie.delete("car")
trie.dump()
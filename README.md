# Compressed Trie Implementation

A Python implementation of a compressed trie (radix trie).

This structure stores string labels on edges instead of single characters,
reducing the number of intermediate nodes compared to a standard trie.

## Features

- insert words with associated values
- delete words
- search for stored words
- dump trie structure as JSON

## Notes

This implementation uses `$` as an end-of-word marker.

## Example

```python
from trie import Trie

trie = Trie()
trie.insert("cat", 1)
trie.insert("car", 2)
trie.insert("dog", 3)

trie.search("cat")
trie.delete("car")
trie.dump()

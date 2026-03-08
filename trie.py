"""
Compressed Trie (Radix Trie) implementation in Python.

This trie stores string labels on edges instead of single characters,
which reduces the number of intermediate nodes compared to a standard trie.

Supported operations:
- insert(word, value)
- delete(word)
- search(word)
- dump() for debugging and visualization
"""



from __future__ import annotations
from typing import List
import json
import os

verbose = False

# Node used in the compressed trie
# None-leaf nodes have:
#     value = None (the Python None)
#     branches = List of branches.
#                Each branch is an object with keys 'label' and 'child',
#                Here 'label' is the branch label.
#                Here 'child' points to the corresponding child Node.
# Leaf nodes have:
#     value = the value associated to that branch path.
#     branches = Empty list.
#
# Note: You do not need to sort the list of branches.  The dump function takes care of this for printing.
# Utility method for debugging / structure visualization
class Node():
    def  __init__(self,
                  value      : int = None,
                  branches   : List[None] = None):
        self.value      = value
        self.branches   = branches

class Trie():
    def __init__(self,
                 root: Node = None):
         self.root = None

    
    def dump(self):
        def _to_dict(node) -> dict:
            st = []
            node.branches.sort(key=lambda x:x['label'])
            for b in node.branches:
                st.append({'label':b['label'],'child':_to_dict(b['child'])})
            return {
                "value"      : node.value,
                "branches"   : st
            }
        if self.root == None:
            dict_repr = {}
        else:
            dict_repr = _to_dict(self.root)
        print(json.dumps(dict_repr,indent = 2))

    def insert(self,word,value):
        new_node = Node(value,[])

        if self.root is None:
                self.root = Node(None, [{'label': word, 'child': Node(None, [{'label': '$', 'child': new_node}])}])
        else:
            current_node = self.root     
        
            while current_node is not None:
                first_c = word[0]
                new_prefix = ""
                new_branch = ""
                make_branch = False
                index = -1

                for i in range(len(current_node.branches)):
                    if first_c == current_node.branches[i]['label'][0]:
                        index = i
                        break
                if index != -1:
                    branch_label = current_node.branches[index]['label']
                    for i in range(min(len(word), len(branch_label))):
                        if word[i] != branch_label[i]:
                            new_prefix = branch_label[:i]
                            separated_word = branch_label[i:]
                            new_branch_word = word[i:]
                            current_node.branches[index]['label'] = new_prefix
                            separated_node = Node(
                                None, [{'label': separated_word, 'child': current_node.branches[index]['child']}]
                            )
                            current_node.branches[index]['child'] = separated_node
                            new_branch = {
                                'label': new_branch_word,
                                'child': Node(None, [{'label': '$', 'child': new_node}])
                            }
                            separated_node.branches.append(new_branch)
                            return

                    if len(word) > len(branch_label):
                        word = word[len(branch_label):]
                        current_node = current_node.branches[index]['child']
                    else:
                        current_node.branches[index]['child'].branches.append({
                            'label': '$',
                            'child': new_node
                        })
                        return

                else:
                    current_node.branches.append({
                        'label': word,
                        'child': Node(None, [{'label': '$', 'child': new_node}])
                    })
                    return

        
    # Delete the word and the associated value.
    def delete(self,word):
      
        current_node = self.root
        new_word = word
        parent_node = None  

        while current_node is not None:
            index = -1

            first_c = new_word[0]
            for i in range(len(current_node.branches)):
                if current_node.branches[i]['label'][0] == first_c:
                    index = i
                    break

            branch_label = current_node.branches[index]['label']
            new_word = new_word[len(branch_label):]

            if len(new_word) == 0:
                del current_node.branches[index]

                no_dollar_branches = [
                branch for branch in current_node.branches if branch['label'] != "$"
            ]


                if len(no_dollar_branches) == 1 and parent_node is not None:
                    target_child = no_dollar_branches[0]
                    parent_label = parent_node['label']
                    current_label = target_child['label']

                    new_label = parent_label + current_label
                    parent_node['label'] = new_label
                    parent_node['child'] = target_child['child']

                    current_node.branches = []
                return


            parent_node = current_node.branches[index]
            current_node = current_node.branches[index]['child']


    # Search for a word and print its associated value
    def search(self,word):
        current_node = self.root
        new_word = word
        while current_node is not None:
            index = -1

            first_c = new_word[0]
            for i in range(len(current_node.branches)):
                if current_node.branches[i]['label'][0] == first_c:
                    index = i
                    break

            branch_label = current_node.branches[index]['label']
            new_word = new_word[len(branch_label):]

            if len(new_word) == 0:
                child_branches = current_node.branches[index]['child'].branches
                for branch in child_branches:
                    if branch['label'] == '$':
                        return print(branch['child'].value)
           
            current_node = current_node.branches[index]['child'] 
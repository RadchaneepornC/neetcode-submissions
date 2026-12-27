# Group Anagrams (Medium)
# Given an array of strings strs, group all anagrams together into sublists. You may return the output in any order.

# An anagram is a string that contains the exact same characters as another string, but the order of the characters can be different.


# my interpreatation: anagram = same unique character and same number of occurance 

# example of test case
# (I) Normal case, unique element 
# Input: strs = ["act","pots","tops","cat","stop","hat"]
# Output: [["hat"],["act", "cat"],["stop", "pots", "tops"]]

# (II)  Repeated letters in the same anagram group
# strs = ["aab", "aba", "baa"]
# # Expected: [["aab", "aba", "baa"]]

# (III) Same letters, different repeat counts (should NOT group)
# strs = ["aab", "abb"]
# # Expected: [["aab"], ["abb"]]

# (IV) Repeated letters mixed with other anagrams
# strs = ["aab", "abb"]
# Expected: [["aab"], ["abb"]]

#  (V) Every character repeated
# strs = ["zzzz", "zzz", "zz", "z"]
# # Expected: [["zzzz"], ["zzz"], ["zz"], ["z"]]

# (VI) Empty string edge case
# strs = ["", ""]
# # Expected: [["", ""]]
class Solution:
    # join is O(m), but sorted(string) is O(m log m), and the larger one dominates. Also define m as the length of the longest string, since lengths vary.
    # sorted: O(m log m), join: O(m) -> O(m log m) per string, m = length of the longest string
    # Time Complexity:: iterations × work per iteration.
    # Time Complexity: O(n * m log m), n = len(strs), m = length of the longest string
    
    #  Extra Space: O(n * m), dict_ana has up to n keys of length m

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict_ana = {}
        for string in strs:
            # need to join the sorted list since the list can't be used as the dictionary key
            if ''.join(sorted(string)) in dict_ana:
                dict_ana[''.join(sorted(string))].append(string)
            else:
                dict_ana[''.join(sorted(string))] = [string]
        return [i for i in dict_ana.values()]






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
    # Time Complexity: O(n), n = len(strs)
    # Extra Space: O(n), the dict_ana

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict_ana = {}
        # O(n) time
        for string in strs:
            # need to join the sorted list since the list can't be used as the dictionary key
            # max at O(m) time, when m = len(str)
            if ''.join(sorted(string)) in dict_ana:
                dict_ana[''.join(sorted(string))].append(string)
            else:
                dict_ana[''.join(sorted(string))] = [string]
        return [i for i in dict_ana.values()]






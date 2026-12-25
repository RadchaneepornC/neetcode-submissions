# 10.38
class Solution:
    # O(n^2) time complexity 
    # O(n) space

    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s)!=len(t):
            return False
        
        dict_s = {}
        dict_t = {}
        # O(n) time
        for i in s:
            if i not in dict_s:
                dict_s[i]=1
            else:
                dict_s[i]+=1
        # O(n) time
        for j in t:
            if j not in dict_t:
                dict_t[j]=1
            else:
                dict_t[j]+=1
        # O(n) time 
        for e in dict_s: #anything between dict_s or dict_t
            #O(1)
            if e in dict_t and dict_s[e] == dict_t[e]:
                continue
            elif e in dict_t and dict_s[e] != dict_t[e]:
                return False
            else:
                return False

        return True

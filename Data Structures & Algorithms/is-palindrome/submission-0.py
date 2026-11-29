class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        if len(s) == 1:
            return True
        #'wasitacaroracatisaw' -> len = 19
        # 0 = -1 : w=w
        # 1 = -2 : a=a
        # 2 = -3 : s=s
        # 3 = -4 : i=i
        # ...
        # 9 = -10: o=o

        # remove space and filter only the numeric and alphabet
        s_split = s.split()
        s_split_alphanu = []
        # concat back to the string
        str_s = ''.join(s_split)
        # filter only the str and the number only 
        for i in str_s:
            if 'a'<=i.lower()<='z':
                s_split_alphanu.append(i.lower())
            elif '0'<=i<='9':
                s_split_alphanu.append(i)
            
        str_filter = ''.join(s_split_alphanu)

        # check palindrome
        palin = True
        n = len(str_filter)
        for i in range(n//2):
            if str_filter[i]!=str_filter[-(i+1)]:
                palin = False
                break
        return palin





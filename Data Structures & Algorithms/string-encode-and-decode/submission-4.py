# 256 ASCII values covers:

# - digits 0–9
# - uppercase and lowercase letters
# - punctuation and symbols such as #, ,, ;, /
# - spaces, plus control characters like newline \n and tab \t
# - extended characters (codes 128–255)

# class Solution:

#     def encode(self, strs: List[str]) -> str:
#         ans = ''
#         for i in strs:
#             ans+=i
#             ans+='[PAD]' # any character is not safe to use as the separator, since the separator can contain in the input string 
#         return ans
#     def decode(self, s: str) -> List[str]:
#         return s.split('[PAD]')

class Solution:
    # time complexity: encode: O(n), decode: O(n) where n = the total number of the element
    # fail case: strs=["we","say",":","yes","!@#$%^&*()"]

    def encode(self, strs: List[str]) -> str:
        ans = []
        for i in strs:
            ans.append(f'<{len(i)}>#{i}')
        # try to avoid the method of setting ans as the string and add the str incrementally since it cost time complexity O(n^2), try to use the list and join later instead
        return ''.join(ans) # # '<2>#we<3>#say<1>#:<3>#yes<10>#!@#$%^&*()'
    
    def decode(self, s: str) -> List[str]:
        result = []
        i=0
        while i< len(s):
            # window = int(s[0]) #this is not work for the number more than 9 e.g. 1 will be retrived rather than 10
            start = s.find('<',i)
            end = s.find('>',i)
            length = int(s[start+1:end])           
            element = s[end+2:end+2+length]
            result.append(element)
            i=end+2+length
            # s = s[end+2+length:] #try to avoid the shink since it cost O(n^2)
        return result




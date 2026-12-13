class Solution:
    # "4#Neet4#Code"
    # length of word + delimiter + word
    def encode(self, strs: List[str]) -> str:
        res = ""
        for word in strs:
            res += str(len(word)) + "#" + word
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0 # pointer for the start of encoded seq (at each number)

        # iterate over the chars in string by index
        while i < len(s):
            # set 
            j = i 

            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])
            word = s[j+1:j+1+length]
            res.append(word)
            # update i 
            i = j+1+length

        return res

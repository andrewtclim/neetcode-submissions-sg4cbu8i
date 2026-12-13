class Solution:
    def isPalindrome(self, s: str) -> bool:
        # init pointers from both sides
        l, r = 0, len(s)-1

        while l < r:
            # skip all non alnum chars (left side)
            while l < r and not s[l].isalnum():
                l += 1
            # skip from the right side
            while l < r and not s[r].isalnum():
                r -= 1
            # check from both sides
            if s[l].lower() != s[r].lower():
                return False
            # slide pointer
            l += 1
            r -= 1
        
        # if we pass through the whole loop -> valid palindrome
        return True

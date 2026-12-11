class Solution:
    def isPalindrome(self, s: str) -> bool:
        fuck=""
        for f in s:
            if f.isalnum():
                fuck+=f.lower()
        if fuck==fuck[::-1]:
            return True
        else:
            return False
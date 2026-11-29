class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = ""
        for i in range(len(s)):
            if s[i].isalnum():
                cleaned += s[i].lower()
        mid = len(cleaned) // 2
        for i in range(mid):
            if cleaned[len(cleaned) - i - 1] != cleaned[i]:
                return False
        return True
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefixstring = ""
        for i in words:
            prefixstring = prefixstring + i
            if prefixstring == s:
                return True
            if len(prefixstring) > len(s):
                return False
        return False

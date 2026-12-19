class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        new=''
        for i in words:
            new+=i

            if new==s:
                return True
                break
        else:
            return False


    
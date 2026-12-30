class Solution:
    def reverseString(self, s: list[str]) -> None:
        def hh(l: int, r: int) -> None:
            if l >= r:
                return
            s[l], s[r] = s[r], s[l]
            hh(l + 1, r - 1)

        hh(0, len(s) - 1) 
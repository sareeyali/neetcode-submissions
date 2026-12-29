from collections import Counter

class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        chars_count = Counter(chars)

        return sum(
            len(word)
            for word in words
            if all(cnt <= chars_count[c] for c, cnt in Counter(word).items())
        )
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts_s = Counter(s)
        print(counts_s)
        counts_t = Counter(t)
        print(counts_t)
        return counts_s == counts_t
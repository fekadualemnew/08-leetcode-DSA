class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        pCount = Counter(p)
        window = defaultdict(int)
        left = 0
        ans = []

        for right in range(len(s)):
            window[s[right]] += 1

            if right - left + 1 > len(p):
                window[s[left]] -= 1
                if window[s[left]] == 0:
                    del window[s[left]]
                left += 1
            if pCount == window:
                ans.append(left)

        return ans

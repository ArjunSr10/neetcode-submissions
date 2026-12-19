class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = defaultdict(list)
        for s in strs:
            charArray = self.countLetters(s)
            hashMap[tuple(charArray)].append(s)

        return list(hashMap.values())
    
    def countLetters(self, s: str) -> List[int]:
        charArray = [0] * 26
        for c in s:
            charArray[ord(c) - ord('a')] += 1
        
        return charArray

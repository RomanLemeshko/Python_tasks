# https://leetcode.com/problems/longest-common-prefix/description/

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if len(strs) == 0:
            return ""
        
        sample = strs[0]

        for index, char in enumerate(sample):
            for word_index in range(1, len(strs)):
                 word = strs[word_index]

                 if index >= len(word) or word[index] != char:
                     return sample[:index]
                 
        return sample
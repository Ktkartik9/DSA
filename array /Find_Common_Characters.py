# Problem: Find Common Characters

# Method: Character Sweep & In-Place Removal

# Logic: 

            """For each character i in words[0] check if i appears in every word if so
               append i to ans and remove one occurrence of i from words[1:] so duplicate
               common letters are handled accurately"""


class Solution:
    def commonChars(self, words):
        ans = []

        for i in words[0]:
            count = 0

            for j in words:
                if i in j:
                    count += 1

            if count == len(words):
                ans.append(i)

                for j in range(1, len(words)):
                    words[j] = words[j].replace(i, "", 1)

        return ans

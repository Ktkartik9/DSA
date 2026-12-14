# Problem: Find Words That Can Be Formed by Characters

# Method: Character Pool Simulation 

# Logic: 

              """For each word i copy chars into a list and consume each character j if present
                 if all characters match  add len(i) to ans otherwise break early"""

class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:

        ans = 0
        for i in words:
            copy =list(chars)

            for j in i:
                if j in copy:
                    copy.remove(j)
                else:
                    break
            else:
                ans += len(i)

        return ans 



        

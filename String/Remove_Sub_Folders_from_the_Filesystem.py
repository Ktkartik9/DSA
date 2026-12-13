# Problem: Remove Sub-Folders from the Filesystem

# Method: Lexicographical Sort & Prefix Check
    
# Logic: 

              """Sort folder lexicographically so parent folders precede sub-folders for each path i
                 skip it if it starts with any already-kept folder j + "/" (avoiding false matches
                 like "/a2" under "/a") otherwise append i to ans"""


class Solution:
    def removeSubfolders(self, folder) -> list[str]:
        ans = []
        folder.sort()

        for i in folder:
            flag = True
            for j in ans:
                if i.startswith(j + "/"):
                    flag = False
                    break
            if flag:
                ans.append(i)

        return ans

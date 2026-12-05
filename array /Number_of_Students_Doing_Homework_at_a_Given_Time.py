# Problem: Number of Students Doing Homework at a Given Time

# Method: Linear Scan & Range Check

# Logic: 
        """Count how many students i have queryTime within their inclusive [startTime[i] endTime[i]] interval"""


class Solution:
    def busyStudent(self, startTime, endTime, queryTime):
        count = 0

        for i in range(len(startTime)):
            if startTime[i] <= queryTime <= endTime[i]:
                count += 1

        return count

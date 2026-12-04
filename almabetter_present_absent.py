#You are given a string s representing an attendance record for a student where each character signifies whether the student was 
# absent, late, or present on that day. The record only contains the following three characters:

# 'A': Absent. 'L': Late. 'P': Present. The student is eligible for an attendance award if they meet both of the following criteria:

# The student was absent ('A') for strictly fewer than 2 days total. The student was never late ('L') for 3 or more consecutive days. 
# Return true if the student is eligible for an attendance award, or false otherwise.

# Example 1: Input: s = "PPALLP" Output: true Explanation: The student has fewer than 2 absences and was never late 3 or more consecutive days.

# Example 2: Input: s = "PPALLL" Output: false Explana…

inp = input()
criteria1 = False
count_absent = 0
for x in inp:
    if x == "A":
        count_absent += 1
    
if count_absent < 2:
    criteria1 = True

criteria2 = True
for i in range(len(inp) - 2):
    if inp[i : i + 3] == "LLL":
        criteria2 = False

if criteria1 and criteria2:
    print("True")
else:
    print("False")




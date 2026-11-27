import os

# Time Complexity: O(1)
# Space Complexity: O(1)
def timeConversion(s):
    period = s[-2:]
    hour = int(s[:2])
    minutes_seconds = s[2:8]

    if period == "AM":
        if hour == 12:
            hour = 0
    else:
        if hour != 12:
            hour += 12

    return f"{hour:02d}{minutes_seconds}"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    s = input()
    result = timeConversion(s)
    fptr.write(result + '\n')
    fptr.close()

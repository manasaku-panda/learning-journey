# Check whether the string is a palindrome after ignoring spaces and case.

s = "A man a plan a canal Panama"
actualstring = ''.join(s.split()).lower()
print("Palli" if actualstring == actualstring[::-1] else "Not Palli")
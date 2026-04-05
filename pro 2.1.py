def longest_palindrome(s):
    max_str = ""
    for i in range(len(s)):
        for j in range(i, len(s)):
            sub = s[i:j+1]
            if sub == sub[::-1]:   
                if len(sub) > len(max_str):
                    max_str = sub
    return max_str

print(longest_palindrome("cbb"))

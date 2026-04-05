def min_window(s, t):
    min_str = ""
    for i in range(len(s)):
        for j in range(i, len(s)):
            sub = s[i:j+1]
            valid = True
            for ch in t:
                if sub.count(ch) < t.count(ch):
                    valid = False
                    break
            if valid:
                if min_str == "" or len(sub) < len(min_str):
                    min_str = sub
    return min_str

print(min_window("A", "A"))

def first_repeat(s):
    seen = set()
    for ch in s:
        if ch in seen:
            return ch
        seen.add(ch)
    return None

print(first_repeat("abcab"))
print(first_repeat("abcd"))
print(first_repeat("xyzzx"))

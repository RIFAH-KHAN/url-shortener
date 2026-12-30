def is_anagram(s, t):
    if len(s) != len(t):
        return False

    count = {}

    for ch in s:
        count[ch] = count.get(ch, 0) + 1

    for ch in t:
        if ch not in count:
            return False
        count[ch] = count[ch] - 1
        if count[ch] < 0:
            return False

    return True


print(is_anagram("listen", "silent"))  # True
print(is_anagram("rat", "car"))        # False
print(is_anagram("", ""))              # True

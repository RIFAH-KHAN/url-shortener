def first_unique(s):
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1

    for ch in s:
        if count[ch] == 1:
            return ch

    return None 


print(first_unique("leetcode"))
print(first_unique("aabb"))
print(first_unique("z"))
print(first_unique(""))

def pal(s): 
    f = [0] * 128
    for c in s:
        f[ord(c)] += 1
    center = -1
    for i in range(128):
        if f[i] % 2 == 1:
            center = i
            break
    left = []
    for i in range(128):
        left.append(chr(i) * (f[i] // 2))
    left_str = ''.join(left)
    right_str = left_str[::-1]
    if center != -1:
        return left_str + chr(center) + right_str
    else:
        return left_str + right_str


n = int(input())
posled = input()
print(pal(posled))
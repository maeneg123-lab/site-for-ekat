def new(s):
    s = list(s)
    t = False
    s_list = [["(", ")"], ["{", "}"], ["[", "]"]]
    for i in s_list:
        if s == []:
            break
        if s[0] == i[0]:
            for j in s:
                if j == i[1]:
                    s.remove(s[0])
                    s.remove(j)
                    t = True
                    break
        else:
            t = False
    if t == False:
        return False
    return True

print(new("([)]"))
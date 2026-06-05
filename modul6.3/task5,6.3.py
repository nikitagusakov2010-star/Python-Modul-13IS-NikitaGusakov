s1 = input()
s2 = input()
s3 = input()

lens = [len(s1), len(s2), len(s3)]
lens.sort()

if lens[1] - lens[0] == lens[2] - lens[1]:
    print("YES")
else:
    print("NO")
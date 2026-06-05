
n = input()
digits = [int(d) for d in n]
if max(digits) - min(digits) == sum(digits) - max(digits) - min(digits):
    print("Число интересное")
else:
    print("Число неинтересное")

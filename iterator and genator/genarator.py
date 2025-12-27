"""def test():
    yield 1
    yield 2
    print("Done")

t = test()

next(t)  # 1
next(t)  # 2
next(t)  # Done → StopIteration
"""

def squares(n):
    for i in range(1, n + 1):
        yield i ** 2
        #print(i)#itdoenot work until we use next()

# ---- Using the generator ----
gene = squares(5)
print(next(gene))  # 1
print(next(gene))  # 4
print(next(gene))  # 9
print(next(gene))  # 16
print(next(gene))  # 25
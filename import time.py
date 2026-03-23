import time
import itertools

start = time.time()
hacked=0

pasw="qwerty"

alphabet = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
for i in range(1,10):
    for j in itertools.product(alphabet, repeat=i):
        s = ''.join(j)
        if s == pasw:
            print("hacked")
            hacked = 1
            break
    if hacked:
        break
    print(time.time() - start)
            
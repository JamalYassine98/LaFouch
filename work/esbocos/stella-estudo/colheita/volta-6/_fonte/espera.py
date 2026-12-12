import glob, time
for _ in range(110):
    if len(glob.glob("a*.txt")) >= 6:
        break
    time.sleep(5)
print(sorted(glob.glob("a*.txt")))

data = open("datasets/rosalind_fib.txt").read().split()
n, k = int(data[0]), int(data[1])

f = [0] * (n + 1)
f[1] = 1
f[2] = 1

for i in range(3, n + 1):
    f[i] = f[i - 1] + k * f[i - 2]

print(f[n])
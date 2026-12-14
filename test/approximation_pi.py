
s = 0
i = 0
precision = 0.00001

while 4 / (2*i + 1) >= precision:
    s += ((-1)**i) * (4 / (2*i + 1))
    i += 1

print(f"Approximation of pi: {s}")
print(f"Number of iterations: {i}")

import sys
from collections import defaultdict

containers = defaultdict(int)

part = int(sys.stdin.readline().strip())
if part not in (1, 2): exit(1)
for line in sys.stdin:
    n = int(line)
    containers[n] += 1

result = 1

for i, (k, v) in enumerate(sorted(containers.items(), key=lambda x: x[1], reverse=(part == 1))):
    if i > 2:
        break
    result *= k

print(result)

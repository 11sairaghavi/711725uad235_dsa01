from collections import deque

queue = deque(["Asha", "Ravi", "Meena"])
while queue:
    student = queue.popleft()
    print("Serving", student)

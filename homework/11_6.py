#!/usr/bin/env python3
def weak_collision():
    r_0 = random.randint(0, 255)
    count = 0

    while True:
        r = random.randint(0, 255)
        count += 1

        if r == r_0:
            return count

if __name__ == "__main__":
    import random

    total_weak_collisions = 0
    for i in range(100):
        total_weak_collisions += weak_collision()
    avg_w = total_weak_collisions / 100
    print("Weak Collisions AVG attempts:", avg_w)


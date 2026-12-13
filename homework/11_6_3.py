#!/usr/bin/env python3
def strong_collision():
    num_list = []
    count = 0

    while True:
        r_n = random.randint(0, 255)
        count += 1

        if r_n not in num_list:
            num_list.append(r_n)
        else:
            return count

if __name__ == "__main__":
    import random

    total_strong_collisions = 0
    for i in range(100):
        total_strong_collisions += strong_collision()

    avg_s = total_strong_collisions / 100
    print("Strong Collisions AVG attempts:", avg_s)
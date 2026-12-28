import random
import timeit
from xep_danh_gia import sort_reviews, sort_reviews_v2

reviews = [
    (f"SP{i}", random.randint(1, 5))
    for i in range(10000)
]

time1 = timeit.timeit(
    lambda: sort_reviews(reviews),
    number=100
)

time2 = timeit.timeit(
    lambda: sort_reviews_v2(reviews),
    number=100
)

print(f"Insertion Sort: {time1 / 100:.6f} giây")
print(f"Bubble Sort: {time2 / 100:.6f} giây")
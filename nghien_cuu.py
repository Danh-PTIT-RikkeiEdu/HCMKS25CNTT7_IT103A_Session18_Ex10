"""Nghiên cứu mở rộng: so sánh key= và functools.cmp_to_key khi xếp 10.000 cửa hàng."""
import functools
import random
import timeit
from xep_hang_cua_hang import make_fake_stores


def run_study():
    rng = random.Random(10)
    stores = make_fake_stores(rng, 10000)

    key_calls = [0]

    def get_key(s):
        key_calls[0] += 1
        return (-s[2], -s[4], s[0])

    t1 = timeit.default_timer()
    res_key = sorted(stores, key=get_key)
    ms_key = round((timeit.default_timer() - t1) * 1000, 1)

    cmp_calls = [0]

    def cmp_stores(a, b):
        cmp_calls[0] += 1
        ka = (-a[2], -a[4], a[0])
        kb = (-b[2], -b[4], b[0])
        if ka < kb:
            return -1
        if ka > kb:
            return 1
        return 0

    t2 = timeit.default_timer()
    res_cmp = sorted(stores, key=functools.cmp_to_key(cmp_stores))
    ms_cmp = round((timeit.default_timer() - t2) * 1000, 1)

    print("Cung ket qua:", res_key == res_cmp)
    print("key=       :", key_calls[0], "lan goi,", ms_key, "ms")
    print("cmp_to_key :", cmp_calls[0], "lan goi,", ms_cmp, "ms")


if __name__ == "__main__":
    run_study()

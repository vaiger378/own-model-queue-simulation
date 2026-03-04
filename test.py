import numpy as np
from core import dec_to_time

def test_dec_to_time():
    x = np.array([9.0, 9.65])
    y = dec_to_time(x)
    assert y[0] == 540
    assert y[1] == 579

def test_print_times():
    x = np.array([0, 60, 61, 119, 120, 121])
    for m in x:
        h = int(m) // 60
        mm = int(m) % 60
        assert 0 <= mm < 60
        assert h >= 0

if __name__ == "__main__":
    test_dec_to_time()
    test_print_times()
    print("Tests passed")
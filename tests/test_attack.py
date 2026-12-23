import numpy as np
from lpap import attacks

def test_random_attack():
    random_attack = attacks.RandomAttack(
        X_train=np.array([
            [0.5, 1.2, 3.0],
            [0.6, 3.4, 2.1],
            [3.2, 6.7, 1.0],
            [1.2, 3.0, 9.1],
            [2.5, 1.2, 0.6],
            [1.0, 7.6, 2.3]
        ]),
        y_train=np.array([1,0,1,0,0,1]),
        flip_ratio=0.5,
        mode=None,
        src_class=None,
        tar_class=None,
        seed=42
    )

    print(random_attack._random_samples())

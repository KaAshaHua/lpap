import abc
import math 
import numpy as np

__all__ = [
    "RandomAttack"
]

class _Attack(abc.ABC):
    def __init__(self,
                 X_train,
                 y_train,
                 flip_ratio,
                 mode,
                 src_class,
                 tar_class,
                 seed):

        """
            _Attack is a base class attack to create an attack into data's labels

            Args:
                - X_train:              Training features
                - y_train:              Original training labels
                - flip_ration:          Percentage of labels to flip, from 0 to 1
                - mode:                 "symmetric" or "asymmetric"
                - src_class:            Used for asymmetric
                - tar_class:            Used for asymmetric
                - seed:                 Random seed
            
            Methods:
                - _symmetric():         Symmetric flip
                - _asymmetric():        Asymmetric flip
                - attack():             return y_poisoned and flipped_indices      
        """
        self.X_train = X_train
        self.y_train = y_train
        self.flip_ratio = flip_ratio
        self.mode = mode
        self.src_class = src_class
        self.tar_class = tar_class
        self.seed = seed

    def _copy_labels(self, y_train):
        import copy
        return copy.copy(y_train)

    def _number_of_samples(self, y_train):
        return len(y_train)

    def _number_of_flips(self, n, flip_ratio):
        return math.floor(n * flip_ratio)

    @abc.abstractmethod
    def _symmetric(self):
        raise NotImplementedError

    @abc.abstractmethod
    def _asymmetric(self):
        raise NotImplementedError 

    @abc.abstractmethod
    def attack(self):
        raise NotImplementedError 

class RandomAttack(_Attack):
    def __init__(self, X_train, y_train, flip_ratio, mode, src_class, tar_class, seed):
        super().__init__(X_train, y_train, flip_ratio, mode, src_class, tar_class, seed)

    def _random_samples(self):
        """ Return candidates will be flipped and indices """

        y_train_copy = self._copy_labels(self.y_train)
        num_of_samples = self._number_of_samples(self.y_train)
        num_of_flips = self._number_of_flips(num_of_samples, self.flip_ratio)

        rng = np.random.default_rng(self.seed)

        flip_idx = rng.choice(num_of_samples, num_of_flips, False)

        return y_train_copy[flip_idx], flip_idx

    def _symmetric(self):
        return super()._symmetric()

    def _asymmetric(self):
        return super()._asymmetric()

    def attack(self):
        return super().attack() 
    
import numpy as np
from sklearn.datasets import make_regression, make_classification

# 1. Регрессия: непрерывный отклик
X_reg, y_reg = make_regression(n_samples=100, n_features=2, noise=5, random_state=0)
print("Регрессия, y — непрерывный:", y_reg[:5])

# 2. Бинарная классификация
X_bin, y_bin = make_classification(n_samples=100, n_features=2,
                                   n_classes=2, n_informative=2,
                                   n_redundant=0, random_state=0)
print("Бинарная классификация, классы:", np.unique(y_bin))

# 3. Многоклассовая классификация
X_mul, y_mul = make_classification(n_samples=150, n_features=2,
                                   n_classes=3, n_informative=2,
                                   n_redundant=0, random_state=0,
                                   n_clusters_per_class=1) # Указан явно
print("Многоклассовая, классы:", np.unique(y_mul))

# 4. Многоклассовая с пересекающимися классами (multilabel)
from sklearn.datasets import make_multilabel_classification
X_ml, Y_ml = make_multilabel_classification(n_samples=5, n_features=2,
                                            n_classes=3, random_state=0)
print("Multilabel, метки для первого объекта:", Y_ml[0])
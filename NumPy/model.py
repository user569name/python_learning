import numpy as np

# Линейная модель: a(x) = w0 + w1*x1 + w2*x2
X = np.array([[1.0, 2.0],
              [2.0, 1.5],
              [3.0, 4.0],
              [4.0, 3.5]])
y = np.array([5.0, 4.0, 9.0, 8.0])

# Добавляем столбец единиц для свободного члена w0
X_aug = np.hstack([np.ones((X.shape[0], 1)), X])

# Метод обучения: МНК-решение (нормальное уравнение)
theta_hat = np.linalg.inv(X_aug.T @ X_aug) @ X_aug.T @ y

print("Оценённые параметры [w0, w1, w2]:", theta_hat)
print("Предсказание для x = [2.5, 2.8]:", np.array([1, 2.5, 2.8]) @ theta_hat)
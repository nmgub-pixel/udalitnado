import numpy as np
import matplotlib.pyplot as plt


def plot_circles():
    # Создаем фигуру и оси
    fig, ax = plt.subplots(figsize=(8, 8))

    # Генерируем точки для окружностей
    theta = np.linspace(0, 2 * np.pi, 2000)

    # Окружность 1: (x - 3)^2 + (a - 4)^2 = 25
    x1 = 3 + 5 * np.cos(theta)
    a1 = 4 + 5 * np.sin(theta)
    # Оставляем только дугу a >= -7x
    mask1 = a1 >= -7 * x1
    ax.plot(x1[mask1], a1[mask1], 'b-', linewidth=2.5, label='a >= -7x (Окружность 1)')

    # Окружность 2: (x + 4)^2 + (a - 3)^2 = 25
    x2 = -4 + 5 * np.cos(theta)
    a2 = 3 + 5 * np.sin(theta)
    # Оставляем только дугу a < -7x
    mask2 = a2 < -7 * x2
    ax.plot(x2[mask2], a2[mask2], 'r-', linewidth=2.5, label='a < -7x (Окружность 2)')

    # Прямая стыка a = -7x
    x_line = np.linspace(-3, 2, 100)
    a_line = -7 * x_line
    ax.plot(x_line, a_line, 'k--', alpha=0.5, label='Граница модуля a = -7x')

    # Отмечаем точки стыка
    ax.plot([0, -1], [0, 7], 'ko', markersize=6)
    ax.text(0.3, 0.1, 'A (0; 0)', fontsize=12, fontweight='bold')
    ax.text(-1.8, 7.1, 'B (-1; 7)', fontsize=12, fontweight='bold')

    # Настройки отображения
    ax.set_aspect('equal')
    ax.grid(True, linestyle=':', alpha=0.7)
    ax.axhline(0, color='black', linewidth=1)
    ax.axvline(0, color='black', linewidth=1)

    # Выделяем нужные коридоры для a
    ax.axhspan(-1, 0, color='green', alpha=0.15, label='3 или 4 решения')
    ax.axhspan(7, 8, color='green', alpha=0.15)

    ax.set_xlabel('Ось x', fontsize=12)
    ax.set_ylabel('Ось a', fontsize=12)
    ax.set_title('Графическое решение уравнения x² + a² + x - 7a = |7x + a|', fontsize=14)

    # Ограничения осей для красоты
    ax.set_xlim(-10, 10)
    ax.set_ylim(-3, 10)
    ax.legend(loc='lower left')

    plt.show()


if __name__ == "__main__":
    plot_circles()
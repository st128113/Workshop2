import math
import os
import matplotlib.pyplot as plt

def get_mean(arr):
    return sum(arr) / len(arr)

def get_variance(arr):
    mu = get_mean(arr)
    return sum((x - mu) ** 2 for x in arr) / (len(arr) - 1)

def get_std_dev(arr):
    return math.sqrt(get_variance(arr))

def get_conf_interval(arr, t_student=4.303):
    sx = get_std_dev(arr) / math.sqrt(len(arr))
    return t_student * sx

T_STUDENT = {2: 12.706, 3: 4.303, 4: 3.182, 5: 2.776}

L_y = [10, 20, 30, 40, 50]
U_y = [2.12, 4.66, 7.77, 11.31, 14.14]
S_y_all = [l / u for l, u in zip(L_y, U_y)]

L_x = [10, 20, 30, 40, 50]
U_x = [2.82, 5.30, 8.83, 11.66, 16.26]
S_x_all = [l / u for l, u in zip(L_x, U_x)]

L_m = [10, 20, 30, 40, 50]
U_m = [0.35e-3, 1.06e-3, 1.55e-3, 2.05e-3, 2.68e-3]
S_m_all = [l / (2 * math.sqrt(2) * u) for l, u in zip(L_m, U_m)]

S_y_stat = S_y_all[1:4] 
S_x_stat = S_x_all[1:4]
S_m_stat = S_m_all[:]

mean_Sy = get_mean(S_y_stat)
delta_Sy = get_conf_interval(S_y_stat, T_STUDENT[3])

mean_Sx = get_mean(S_x_stat)
delta_Sx = get_conf_interval(S_x_stat, T_STUDENT[3])

mean_Sm = get_mean(S_m_stat)
delta_Sm = get_conf_interval(S_m_stat, T_STUDENT[5])

K = mean_Sm / mean_Sy
delta_K = K * math.sqrt((delta_Sm/mean_Sm)**2 + (delta_Sy/mean_Sy)**2)

print("--- РЕЗУЛЬТАТЫ ДЛЯ ОТЧЕТА ---")
print(f"Sy = {mean_Sy:.3f} +- {delta_Sy:.3f} мм/В")
print(f"Sx = {mean_Sx:.3f} +- {delta_Sx:.3f} мм/В")
print(f"Sm = {mean_Sm:.1f} +- {delta_Sm:.1f} мм/В")
print(f"K = {K:.0f} +- {delta_K:.0f}")


def plot_sens(U, S, mean_val, delta, title, filename, style_config):
    plt.figure(figsize=(9, 6))
    
    plt.rcParams.update(style_config['params'])
    
    plt.axhline(mean_val, color=style_config['line_col'], label=f'Среднее: {mean_val:.2f}')
    plt.fill_between([min(U), max(U)], mean_val-delta, mean_val+delta, 
                     color=style_config['fill_col'], alpha=0.2, label='Довер. интервал')

    plt.scatter(U, S, color=style_config['point_col'], s=80, edgecolors='black', 
                zorder=3, marker=style_config['marker'], label='Эксперимент')
    
    plt.title(title, pad=20)
    plt.xlabel('Напряжение $U$, В')
    plt.ylabel('Чувствительность $S$, мм/В')
    plt.grid(True, which='both', linestyle='--', alpha=0.5)
    plt.legend()
    plt.tight_layout()
    
    if not os.path.exists(style_config['dir']): os.makedirs(style_config['dir'])
    plt.savefig(os.path.join(style_config['dir'], filename), dpi=300)
    plt.close()

style_1 = {
    'dir': 'my_plots',
    'line_col': '#1f77b4',
    'fill_col': '#1f77b4',
    'point_col': '#ff7f0e',
    'marker': 'o',
    'params': {'font.size': 12, 'axes.titlesize': 14, 'grid.color': '#cccccc'}
}

for style in [style_1]:
    plot_sens(U_y, S_y_all, mean_Sy, delta_Sy, 'Чувствительность вертикальных пластин (ПВО)', 'pvo.png', style)
    plot_sens(U_x, S_x_all, mean_Sx, delta_Sx, 'Чувствительность горизонтальных пластин (ПГО)', 'pgo.png', style)
    plot_sens(U_m, S_m_all, mean_Sm, delta_Sm, 'Максимальная чувствительность (вход Y)', 'max_sens.png', style)
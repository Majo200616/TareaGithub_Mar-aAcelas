# Tarea Git hub.py
#María José Acelas León
import numpy as np
import matplotlib.pyplot as plt

# 1. Crear un vector de tamaño 720 con valores aleatorios
vector = np.random.rand(720)  # números entre 0 y 1

# 2. Hacer reshape a (120, 6)
matriz = vector.reshape(120, 6)


# 3. Hacer la transpuesta y crear dos copias con diferente orden de almacenamiento
matriz_T_F = np.transpose(matriz).copy(order='F')  # order Fortran (columna mayor)
matriz_T_C = np.transpose(matriz).copy(order='C')  # order C (fila mayor)

# 4. Generar un subplot con 6 paneles, con proporciones diferentes
fig, axs = plt.subplots(2, 3, figsize=(15, 8))  # 2 filas, 3 columnas
axs = axs.ravel()  # Aplanamos el array de ejes para manejarlos más fácil

# 5. En cada panel un gráfico diferente usando como datos cada fila de la matriz
# Nota: tomaremos las primeras 6 filas de la matriz para mostrar en cada gráfico

# Panel 1 - Line plot
axs[0].plot(matriz[0], label="Fila 1")
axs[0].set_title("Line Plot")

# Panel 2 - Scatter plot
axs[1].scatter(range(len(matriz[1])), matriz[1], color='red', label="Fila 2")
axs[1].set_title("Scatter Plot")

# Panel 3 - Bar plot
axs[2].bar(range(len(matriz[2])), matriz[2], color='green', label="Fila 3")
axs[2].set_title("Bar Plot")

# Panel 4 - Histograma
axs[3].hist(matriz[3], bins=5, color='purple', alpha=0.7, label="Fila 4")
axs[3].set_title("Histograma")

# Panel 5 - Pie chart
axs[4].pie(matriz[4], labels=[f"col{i}" for i in range(6)], autopct="%1.1f%%")
axs[4].set_title("Pie Chart")

# Panel 6 - Boxplot
axs[5].boxplot(matriz[5])
axs[5].set_title("Boxplot")

# 6. Títulos, labels, leyendas y cuadrículas
for ax in axs:
    ax.grid(True, linestyle="--", alpha=0.6)   # cuadrícula
    ax.legend(loc="best", fontsize=8, frameon=False) if ax.get_legend_handles_labels()[0] else None

# Ajustar espacio entre gráficos
plt.tight_layout()
plt.show()






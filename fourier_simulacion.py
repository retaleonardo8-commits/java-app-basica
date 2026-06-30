"""
Actividad formativa 2: Simulación y análisis de señales con Transformada de Fourier
Autor: Christopher Leonardo Reta Diosdado

Este script genera señales elementales en el dominio del tiempo y calcula su
Transformada Discreta de Fourier (DFT) usando np.fft.fft(). También verifica
propiedades de la Transformada de Fourier: linealidad, desplazamiento temporal
y escalamiento en frecuencia.

Requisitos:
    pip install numpy matplotlib

Ejecución:
    python fourier_simulacion.py
"""

import os
import numpy as np
import matplotlib.pyplot as plt

# Carpeta de salida para guardar gráficas
OUTPUT_DIR = "imagenes"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Parámetros generales de simulación
FS = 1000           # Frecuencia de muestreo en Hz
T_TOTAL = 1.0       # Duración total en segundos
N = int(FS * T_TOTAL)
t = np.arange(N) / FS


def calcular_fft(x, fs=FS):
    """Calcula la FFT centrada, frecuencia, magnitud normalizada y fase."""
    X = np.fft.fft(x)
    X_shift = np.fft.fftshift(X)
    freqs = np.fft.fftshift(np.fft.fftfreq(len(x), d=1/fs))
    magnitud = np.abs(X_shift) / len(x)
    fase = np.angle(X_shift)
    return freqs, magnitud, fase, X


def graficar_senal_y_espectro(nombre, x, archivo):
    """Grafica una señal en tiempo, magnitud de FFT y fase de FFT."""
    freqs, magnitud, fase, _ = calcular_fft(x)

    fig, axes = plt.subplots(3, 1, figsize=(10, 8), constrained_layout=True)
    fig.suptitle(nombre, fontsize=15)

    axes[0].plot(t, x)
    axes[0].set_title("Dominio del tiempo")
    axes[0].set_xlabel("Tiempo [s]")
    axes[0].set_ylabel("Amplitud")
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(freqs, magnitud)
    axes[1].set_title("Magnitud del espectro de frecuencia")
    axes[1].set_xlabel("Frecuencia [Hz]")
    axes[1].set_ylabel("|X(f)|")
    axes[1].set_xlim(-250, 250)
    axes[1].grid(True, alpha=0.3)

    axes[2].plot(freqs, fase)
    axes[2].set_title("Fase del espectro de frecuencia")
    axes[2].set_xlabel("Frecuencia [Hz]")
    axes[2].set_ylabel("Fase [rad]")
    axes[2].set_xlim(-250, 250)
    axes[2].grid(True, alpha=0.3)

    ruta = os.path.join(OUTPUT_DIR, archivo)
    plt.savefig(ruta, dpi=180)
    plt.close(fig)
    print(f"Gráfica guardada: {ruta}")


# 1. Definición de señales elementales
senal_senoidal = np.sin(2 * np.pi * 50 * t)
pulso_rectangular = np.where((t >= 0.40) & (t <= 0.60), 1.0, 0.0)
funcion_escalon = np.where(t >= 0.50, 1.0, 0.0)

# 2. Gráficas principales
graficar_senal_y_espectro("Señal senoidal de 50 Hz", senal_senoidal, "senal_senoidal_fft.png")
graficar_senal_y_espectro("Pulso rectangular centrado", pulso_rectangular, "pulso_rectangular_fft.png")
graficar_senal_y_espectro("Función escalón unitario", funcion_escalon, "funcion_escalon_fft.png")

# 3. Propiedad de linealidad: F{a*x1 + b*x2} = a*F{x1} + b*F{x2}
x1 = np.sin(2 * np.pi * 50 * t)
x2 = 0.5 * np.sin(2 * np.pi * 120 * t)
a, b = 1.0, 1.0
x_lineal = a * x1 + b * x2
_, _, _, X1 = calcular_fft(x1)
_, _, _, X2 = calcular_fft(x2)
_, _, _, X_lineal = calcular_fft(x_lineal)
error_linealidad = np.max(np.abs(X_lineal - (a * X1 + b * X2)))

freqs, mag_lineal, _, _ = calcular_fft(x_lineal)
fig, axes = plt.subplots(2, 1, figsize=(10, 6), constrained_layout=True)
fig.suptitle("Propiedad de linealidad", fontsize=15)
axes[0].plot(t, x_lineal)
axes[0].set_xlim(0, 0.10)
axes[0].set_title("Suma de senoidales: 50 Hz + 120 Hz")
axes[0].set_xlabel("Tiempo [s]")
axes[0].set_ylabel("Amplitud")
axes[0].grid(True, alpha=0.3)
axes[1].plot(freqs, mag_lineal)
axes[1].set_xlim(-180, 180)
axes[1].set_title(f"Espectro con picos en ±50 Hz y ±120 Hz. Error linealidad: {error_linealidad:.2e}")
axes[1].set_xlabel("Frecuencia [Hz]")
axes[1].set_ylabel("|X(f)|")
axes[1].grid(True, alpha=0.3)
plt.savefig(os.path.join(OUTPUT_DIR, "propiedad_linealidad.png"), dpi=180)
plt.close(fig)

# 4. Desplazamiento en el tiempo: cambia la fase y conserva la magnitud
desplazamiento_muestras = int(0.05 * FS)  # 50 ms
senal_desplazada = np.roll(senal_senoidal, desplazamiento_muestras)
freqs, mag_original, fase_original, _ = calcular_fft(senal_senoidal)
_, mag_desplazada, fase_desplazada, _ = calcular_fft(senal_desplazada)

fig, axes = plt.subplots(3, 1, figsize=(10, 8), constrained_layout=True)
fig.suptitle("Propiedad de desplazamiento temporal", fontsize=15)
axes[0].plot(t, senal_senoidal, label="Original")
axes[0].plot(t, senal_desplazada, label="Desplazada 50 ms", alpha=0.75)
axes[0].set_xlim(0, 0.15)
axes[0].set_title("Comparación en el tiempo")
axes[0].set_xlabel("Tiempo [s]")
axes[0].set_ylabel("Amplitud")
axes[0].legend()
axes[0].grid(True, alpha=0.3)
axes[1].plot(freqs, mag_original, label="Original")
axes[1].plot(freqs, mag_desplazada, "--", label="Desplazada")
axes[1].set_xlim(-100, 100)
axes[1].set_title("La magnitud se mantiene casi igual")
axes[1].set_xlabel("Frecuencia [Hz]")
axes[1].set_ylabel("|X(f)|")
axes[1].legend()
axes[1].grid(True, alpha=0.3)
axes[2].plot(freqs, fase_original, label="Fase original")
axes[2].plot(freqs, fase_desplazada, "--", label="Fase desplazada")
axes[2].set_xlim(-100, 100)
axes[2].set_title("La fase cambia por el desplazamiento")
axes[2].set_xlabel("Frecuencia [Hz]")
axes[2].set_ylabel("Fase [rad]")
axes[2].legend()
axes[2].grid(True, alpha=0.3)
plt.savefig(os.path.join(OUTPUT_DIR, "propiedad_desplazamiento.png"), dpi=180)
plt.close(fig)

# 5. Escalamiento en frecuencia: aumentar la frecuencia desplaza los picos del espectro
senal_50hz = np.sin(2 * np.pi * 50 * t)
senal_100hz = np.sin(2 * np.pi * 100 * t)
freqs, mag_50, _, _ = calcular_fft(senal_50hz)
_, mag_100, _, _ = calcular_fft(senal_100hz)

fig, axes = plt.subplots(2, 1, figsize=(10, 6), constrained_layout=True)
fig.suptitle("Escalamiento en frecuencia", fontsize=15)
axes[0].plot(t, senal_50hz, label="50 Hz")
axes[0].plot(t, senal_100hz, label="100 Hz", alpha=0.75)
axes[0].set_xlim(0, 0.06)
axes[0].set_title("Al duplicar la frecuencia, hay más ciclos en el mismo tiempo")
axes[0].set_xlabel("Tiempo [s]")
axes[0].set_ylabel("Amplitud")
axes[0].legend()
axes[0].grid(True, alpha=0.3)
axes[1].plot(freqs, mag_50, label="50 Hz")
axes[1].plot(freqs, mag_100, label="100 Hz", alpha=0.75)
axes[1].set_xlim(-150, 150)
axes[1].set_title("Los picos del espectro se desplazan de ±50 Hz a ±100 Hz")
axes[1].set_xlabel("Frecuencia [Hz]")
axes[1].set_ylabel("|X(f)|")
axes[1].legend()
axes[1].grid(True, alpha=0.3)
plt.savefig(os.path.join(OUTPUT_DIR, "propiedad_escalamiento.png"), dpi=180)
plt.close(fig)

print("\nResumen de resultados:")
print("1. La senoidal de 50 Hz genera picos de frecuencia en ±50 Hz.")
print("2. El pulso rectangular produce un espectro extendido tipo sinc.")
print("3. El escalón concentra energía en bajas frecuencias y componente DC.")
print(f"4. Error máximo al verificar linealidad: {error_linealidad:.2e}")
print("5. El desplazamiento temporal conserva magnitud y modifica la fase.")
print("6. El aumento de frecuencia desplaza los picos del espectro.")

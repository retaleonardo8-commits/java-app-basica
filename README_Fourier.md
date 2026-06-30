# Actividad formativa 2: Simulación y análisis de señales con Transformada de Fourier

## Objetivo
Analizar señales elementales en el dominio del tiempo y de la frecuencia utilizando Python. Se emplea la Transformada Discreta de Fourier mediante `np.fft.fft()` para obtener la magnitud y fase del espectro de frecuencia.

## Señales analizadas
- Señal senoidal de 50 Hz.
- Pulso rectangular centrado.
- Función escalón unitario.

## Propiedades verificadas
- **Linealidad:** la FFT de una suma de señales coincide con la suma de sus FFT individuales.
- **Desplazamiento temporal:** al desplazar una señal en el tiempo, la magnitud del espectro se conserva y la fase cambia.
- **Escalamiento en frecuencia:** al aumentar la frecuencia de una senoidal, los picos del espectro se desplazan.

## Requisitos
Instalar Python 3 y las siguientes librerías:

```bash
pip install numpy matplotlib
```

## Ejecución
Desde la carpeta del proyecto, ejecutar:

```bash
python fourier_simulacion.py
```

El programa genera las gráficas en la carpeta `imagenes/`.

## Resultados esperados
- La senoidal de 50 Hz muestra picos en ±50 Hz.
- El pulso rectangular presenta un espectro extendido con forma relacionada con la función sinc.
- El escalón concentra energía en frecuencias bajas y en la componente DC.
- La linealidad se comprueba numéricamente con un error muy cercano a cero.

## Autor
Christopher Leonardo Reta Diosdado

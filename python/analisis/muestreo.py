import numpy as np

def seno(f, fs, n):
    t = np.arange(n) / fs # instante de cada muestra, en segundos
    return np.sin(2 * np.pi * f * t) # el seno de f hz evaluado en esos instantes

def frecuencia_aparente(f, fs):
    multiplo = round(f / fs) * fs
    aparente = abs(f - multiplo)
    return aparente


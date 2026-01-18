import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

#Cargar la imagen
imagen = cv2.imread("puente.jpg")  
if imagen is None:
    raise FileNotFoundError("A imagem não foi encontrada.")

#de BGR (OpenCV) a RGB (para trabajar con matplotlib en formato correcto)
imagen_rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)

#copias para las manipulaciones
imagen_roja = imagen_rgb.copy()
imagen_franja = imagen_rgb.copy()
imagen_degrade = imagen_rgb.copy()

#Manipulaciones en formato RGB

#Toda la imagen en tonos de rojo (R=255, G=0, B=0)
imagen_roja[:, :, 1] = 0   # eliminamos canal verde
imagen_roja[:, :, 2] = 0   # eliminamos canal azul

#Franja verde en el centro (RGB = [0,255,0])
alto, ancho, _ = imagen_franja.shape
imagen_franja[alto//3:2*alto//3, :, :] = [0, 255, 0]

#Degradé azul (RGB = [0,0,valor])
for y in range(alto):
    intensidad = int((y / alto) * 255)  # valor de 0 a 255
    imagen_degrade[y, :, 2] = intensidad  # canal azul

#Mostrar imágenes
figura, ejes = plt.subplots(1, 4, figsize=(15, 5))
ejes[0].imshow(imagen_rgb)
ejes[0].set_title("Original (RGB)")
ejes[1].imshow(imagen_roja)
ejes[1].set_title("Vermelho (R)")
ejes[2].imshow(imagen_franja)
ejes[2].set_title("Faixa Verde (G)")
ejes[3].imshow(imagen_degrade)
ejes[3].set_title("Degradê Azul (B)")

for ax in ejes:
    ax.axis("off")

plt.show()

#Guardar resultado en RGB
os.makedirs("resultados", exist_ok=True)
resultado_final = np.hstack((imagen_rgb, imagen_roja, imagen_franja, imagen_degrade))
# Convertimos de nuevo a BGR porque cv2.imwrite guarda en ese formato
cv2.imwrite("resultados/saida_camilo.jpg", cv2.cvtColor(resultado_final, cv2.COLOR_RGB2BGR))

print("Imagem salva em resultados/saida_camilo.jpg")

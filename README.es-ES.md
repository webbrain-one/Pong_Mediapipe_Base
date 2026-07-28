# Juego de Pong con MediaPipe

Juego de Pong impulsado por seguimiento de manos utilizando MediaPipe, OpenCV y Pygame.

## Características
- Juega al Pong utilizando gestos manuales rastreados a través de la cámara web
- Oponente de IA cuando no se detectan manos o la cámara web no está disponible
- Movimiento de paleta receptivo basado en la posición de la mano

## Requisitos
- Python 3.6+
- opencv-python
- mediapipe
- pygame
- numpy
- Acceso a la cámara web (para el seguimiento de manos)

## Instalación
1. Instala los paquetes requeridos:
   ```
   pip install -r requirements.txt
   ```

## Uso
Ejecuta el juego:
```
python pong_mediapipe.py
```

Controles:
- Paleta izquierda: Mueve tu mano izquierda arriba/abajo en el lado izquierdo de la pantalla
- Paleta derecha: Mueve tu mano derecha arriba/abajo en el lado derecho de la pantalla
- Presiona ESC para salir

## Licencia
MIT - ver LICENSE.txt

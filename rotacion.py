import numpy as np

"""
¿Qué hace el programa?

El programa está planteado para que tú seas capaz de ingresar un punto (Coordenadas X, y, z)
y seguido de eso también un angulo y el eje de referencia para rotar.

Se utilizarán distintas funciones, por ejemplo "rot_x" donde se rote usando ese eje de referencia y 
así con los demás ejes.

Se utilizan variables como:

x: tipo float; Es el punto en la coordenada x
y: tipo float; Es el punto en la coordenada y
z: tipo float; Es el punto en la coordenada z

Angulo: Tipo float; Es el angulo en el que se desea rotar
Angulo_rad = np.radians(Angulo): Instrucción para transformar Angulo a radianes ya que es el tipo en el que se trabaja

R = np.array : Es una matriz de rotación, cada función tiene la suya de acuerdo al eje que es

v = vector: Es el vector que el usuario ingresó con las coordenadas x, y, z en ese mismo orden


"""

def rot_x(x: float, y: float, z: float, Angulo: float) -> np.ndarray:
    """
    Rota un punto en el espacio tridimensional en el eje X

    """
    R = np.array([
        [1, 0, 0],
        [0, np.cos(Angulo), -np.sin(Angulo)],
        [0, np.sin(Angulo), np.cos(Angulo)]
    ])
    v = np.array([x, y, z])
    """Se retorna la multiplicación de la matriz de rotación con el vector
    """
    return R @ v


def rot_y(x: float, y: float, z: float, Angulo: float) -> np.ndarray:
    """
    Rota un punto en el espacio tridimensional en el eje y.
    """
    R = np.array([
        [np.cos(Angulo), 0, np.sin(Angulo)],
        [0, 1, 0],
        [-np.sin(Angulo), 0, np.cos(Angulo)]
    ])
    v = np.array([x, y, z])
    """Se retorna la multiplicación de la matriz de rotación con el vector"""
    return R @ v


def rot_z(x: float, y: float, z: float, Angulo: float) -> np.ndarray:
    """
    Rota un punto en el espacio tridimensional en el eje z
    """
    R = np.array([
        [np.cos(Angulo), -np.sin(Angulo), 0],
        [np.sin(Angulo), np.cos(Angulo), 0],
        [0, 0, 1]
    ])
    v = np.array([x, y, z])
    """Se retorna la multiplicación de la matriz de rotación con el vector"""
    return R @ v


def rotar(x: float, y: float, z: float, Angulo: float, eje: str) -> np.ndarray:
    """
    Se mira qué eje se seleccionó y de acuerdo a eso se llama a la función determinada y devuelve el vector ya rotado
    
    """
    if eje == 'x':
        return rot_x(x, y, z, Angulo)
    elif eje == 'y':
        return rot_y(x, y, z, Angulo)
    elif eje == 'z':
        return rot_z(x, y, z, Angulo)
    else:
        raise ValueError("El eje debe ser 'x', 'y' o 'z'.")

"""
Interfaz de pruebas

"""
if __name__ == "__main__":
    print("=== Rotación de un punto en 3D ===")

    """
    Pedir Las coordenadas del vector al usuario por medio de inputs
    """
    x = float(input("Ingrese coordenada X: "))
    y = float(input("Ingrese coordenada Y: "))
    z = float(input("Ingrese coordenada Z: "))
    """
    Pedir el angulo al que se quiere rotar al usuario por medio de input
    """
    Angulo = float(input("Ingrese ángulo de rotación (en grados): "))

    """
    Pedir el eje que se tomará como referencia al usuario por medio de input
    """
    eje = input("Ingrese el eje de rotación (x, y o z): ").lower()

    """ Convertir grados a radianes Para que funcionen las operaciones: """
    Angulo_rad = np.radians(Angulo)

    """ 
    Llamar a la función rotar para hacer los calculos:
    
    """
    resultado = rotar(x, y, z, Angulo_rad, eje)

    print(f"\nPuntos ingresados: ({x}, {y}, {z})")
    print(f"Ángulo ingresado: {Angulo}° alrededor del eje {eje.upper()}")
    """
    print(f"Punto nuevo: {resultado}")
    """
    print(f"Punto nuevo: [{resultado[0]:.3f}, {resultado[1]:.3f}, {resultado[2]:.3f}]")

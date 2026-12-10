
import time
from functools import wraps

# Decorador personalizado
def medir_tiempo(funcion):

    @wraps(funcion)
    def wrapper(*args, **kwargs):

        inicio = time.perf_counter()

        resultado = funcion(*args, **kwargs)

        fin = time.perf_counter()

        tiempo_total = fin - inicio

        print(f"Funcion: {funcion.__name__}")
        print(f"Tiempo de ejecucion: {tiempo_total:.6f} segundos")

        return resultado

    return wrapper


# Funcion que utiliza el decorador
@medir_tiempo
def procesar_datos() -> None:
    print("Procesando datos...")

    time.sleep(2)

    print("Procesamiento finalizado")


# Funcion principal
def main() -> None:
    procesar_datos()


# Punto de entrada
if __name__ == "__main__":
    main()

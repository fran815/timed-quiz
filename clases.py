import threading
import time

class QuizTimer:
    def __init__(self, segundos, lista, funcion_al_terminar):
        self.segundos = segundos
        self.lista = lista
        self.funcion_al_terminar = funcion_al_terminar
        self.timer = None
        self.respondido = False

    def iniciar(self):
        """Arranca el temporizador en segundo plano (Sin bloquerar)"""
        self.respondido = False
        # Se ejecutara la función contar_espera
        self.timer = threading.Thread(target=self.contar_espera)
        self.timer.start()

        mis_opciones = self.lista["opciones"]

        print (self.lista["pregunta"])
        print (f"a) {mis_opciones[0]}, b) {mis_opciones[1]}, c) {mis_opciones[2]}, d) {mis_opciones[3]}")
    

    def contar_espera(self):
        """Corre en segundo plano sin congelar el programa"""
        tiempo_restante = self.segundos
        while tiempo_restante > 0 and not self.respondido:
            time.sleep(1) # Duerme el hilo del reloj
            tiempo_restante -= 1
            # Mostrar segundos restantes
            if self.respondido == False:
                print(f"\rTiempo restante: {(tiempo_restante)}s. Respuesta: ", end="")
            else:
                pass
        
        # Si el tiempo llego a 0 y el usuario no contesto
        if not self.respondido:
            print("\n¡Tiempo fuera!")
            self.funcion_al_terminar()


    def detener(self):
        """Detiene el reloj inmediatamente cuando el usuario responde"""
        self.respondido = True
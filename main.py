import json
import os
import pyautogui
from clases import QuizTimer

directorio = os.path.dirname(__file__)
ruta_json = os.path.join(directorio, "preguntas_respuestas.json")

# OBTENEMOS EL QUIZZ (JSON)
def cargar_datos(ruta):
    if os.path.exists(ruta):
        with open(ruta, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        return datos
    

def tiempo_agotado():
    print("Respuesta incorrecta por lentitud. Siguiente pregunta...")
    pyautogui.press("enter")


# *** INICIA EL JUEDO DE QUIZZ ***
score = 0
elementos = cargar_datos(ruta_json)

for elemento in elementos:
    reloj = QuizTimer(8, elemento, tiempo_agotado)
    reloj.iniciar()

    respuesta = input()
    reloj.detener()

    if respuesta == elemento["respuesta"]:
        score += elemento["valor"]
        print("¡Correcto!\n")
    
    elif respuesta == "":
        print ("No hubo respuesta.\n")
    
    else:
        print("Incorrecto.\n")

print (f"Tu resultado fue un: {score}%")
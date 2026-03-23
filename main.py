import asyncio
import edge_tts
from datetime import datetime

# 1. CONFIGURACIÓN DE DATOS
# TODO: Define un diccionario para las VOCES (Mínimo una femenina y una masculina)
# PISTA: Mujer: "es-MX-DaliaNeural" | Hombre: "es-MX-JorgeNeural"
VOICES ={  
            1: ("Hombre", "es-MX-JorgeNeural"), 
            2: ("Mujer", "es-MX-DaliaNeural")
        }
    # Tu código aquí: "opcion": ("Etiqueta", "ID_Técnico")


# TODO: Define un diccionario para las VELOCIDADES
# PISTA: Normal es "+0%", Lento es "-25%", Rápido es "+25%"
SPEEDS ={  
            1: ("Normal", "+0%"),  
            2: ("Lento", "-25%"), 
            3: ("Rápido", "+25%") 
        }
    # Tu código aquí: "opcion": ("Etiqueta", "Valor_Rate")


async def motor_de_voz_pro():
    print("--- 🎙️ RETO: CONSTRUYE EL MOTOR DE VOZ ---")
    
    # --- ENTRADA DE DATOS ---
    texto = input("\nMensaje a convertir:\n> ")
    
    print("\nSelecciona Voz (Escribe el número de tu opción):")
    # TODO: Muestra las opciones del diccionario VOICES usando un bucle
    for opcion, (etiqueta, _) in VOICES.items():
        print(f"{opcion}. {etiqueta}")
    
    while True:
        try:
            opcion_v = int(input("> "))
            if opcion_v  in VOICES:
                break
            else:
                print("Opción no válida. Por favor, selecciona una opción correcta.")
        except ValueError:
            print("Entrada no válida. Por favor, ingresa un número.")
    
    print("\nSelecciona Velocidad (Escribe el número de tu opción):")
    # TODO: Muestra las opciones del diccionario SPEEDS usando un bucle
    for opcion, (etiqueta, _) in SPEEDS.items():
        print(f"{opcion}. {etiqueta}")
    while True:
        try:
            opcion_s = int(input("> "))
            if opcion_s in SPEEDS:
                break
            else:
                print("Opción no válida. Por favor, selecciona una opción correcta.")
        except ValueError:
            print("Entrada no válida. Por favor, ingresa un número.")

    # --- LÓGICA DE EXTRACCIÓN ---
    # TODO: Obtén el ID de la voz y el valor de velocidad de tus diccionarios
    # PISTA: Piensa qué pasa si el usuario ingresa una opción que no existe
    id_voz = VOICES[opcion_v][1]
    valor_velocidad = SPEEDS[opcion_s][1]

    # --- MANEJO DE ARCHIVOS ---
    # TODO: Crea un nombre de archivo único que incluya la hora, minuto y segundo
    timestamp = datetime.now().strftime("%H%M%S")
    archivo_final = f"audio_{timestamp}.mp3"

    # --- PROCESAMIENTO ASÍNCRONO ---
    print(f"\n⏳ Iniciando locución profesional...")

    # TODO: Configura la clase Communicate de edge_tts y guarda el resultado
    # RECUERDA: Esta es una tarea asíncrona que requiere 'await'
    
    # --- Tu código de procesamiento aquí ---

    communicate = edge_tts.Communicate(texto, id_voz, rate=valor_velocidad)
    await communicate.save(archivo_final)

    print(f"✅ ¡Proceso terminado! Busca tu archivo: {archivo_final}")

if __name__ == "__main__":
    # TODO: Lanza la función principal usando el loop de eventos de asyncio
    asyncio.run(motor_de_voz_pro())
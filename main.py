from pocketflow import Node, Flow
from utils import call_llm
import json

def multiplicar(a,b):
    return a * b

class Preparar(Node):
    def prep(self, shared):
        print("Generando casos de prueba con Gemini...")
        prompt = """
            Genera 10 casos de prueba para una función que multiplique dos números enteros.
            Devuelve únicamente un JSON.
            Ejemplo de respuesta esperada:
            [
                {"a":2,"b":3},
                {"a":0,"b":0},
                {"a":-5,"b":8},
                {"a":1000,"b":500},
                {"a":-7,"b":-9}
            ]
        """
        return prompt

    def exec(self, prompt):
        # Llamamos a Gemini mediante call_llm
        respuesta_texto = call_llm(prompt)
        
        # Limpiamos posibles marcas de formato markdown si la IA las incluye
        limpio = respuesta_texto.strip().replace("```json", "").replace("```", "").strip()
        
        # Convertimos el JSON en lista de Python
        casos = json.loads(limpio)
        return casos
    
    def post(self, shared, prep_res, exec_res):
        # Guardamos la lista de casos en la memoria compartida (shared)
        shared["casos_prueba"] = exec_res
        return "run"

class Ejecutar(Node):
    def prep(self, shared):
        print("Ejecutando pruebas...")
        return shared["casos_prueba"]

    def exec(self, casos):
        resultados = []
        for caso in casos:
            a = caso["a"]
            b = caso["b"]
            res = multiplicar(a, b)
            
            # Guardamos cada caso ejecutado en una lista de diccionarios
            resultados.append({
                "entrada": (a, b),
                "resultado": res
            })
        return resultados
    
    def post(self, shared, prep_res, exec_res):
        # Guardamos la lista de resultados en shared
        shared["ejecuciones"] = exec_res
        return "validate"

class Validar(Node):
    def prep(self, shared):
        print("Validando resultados con Gemini...")
        return shared["ejecuciones"]

    def exec(self, ejecuciones):
        reporte_casos = []
        aprobadas = 0
        fallidas = 0

        # Se aplica la función de enumerate para recorrer los elementos, obteniendo el indice (idx) y el valor del elemento (item)
        for idx, item in enumerate(ejecuciones, start=1):
            entrada = item["entrada"]
            resultado = item["resultado"]
            
            # Prompt específico para validar multiplicación
            prompt = f"""
            Función:
            multiplicar

            Entradas:
            {entrada[0]}
            {entrada[1]}

            Resultado obtenido:
            {resultado}

            ¿El resultado es correcto?

            Responde únicamente PASS o FAIL.
            """
            
            respuesta = call_llm(prompt).strip().upper()
            estado = "PASS" if "PASS" in respuesta else "FAIL"
            
            if estado == "PASS":
                aprobadas += 1
            else:
                fallidas += 1

            reporte_casos.append({
                # start=1. Se iniciara en 1 ya que se especifico en el ciclo
                "numero": idx,
                "entradas": f"{entrada[0]},{entrada[1]}",
                "resultado": resultado,
                "gemini": estado
            })

        return {
            "casos": reporte_casos,
            "total": len(ejecuciones),
            "aprobadas": aprobadas,
            "fallidas": fallidas
        }
    
    def post(self, shared, prep_res, exec_res):
        # Imprimir el reporte final con la estructura requerida
        for caso in exec_res["casos"]:
            print(f"-> Caso {caso['numero']}\n")
            print(f"Entradas:\n{caso['entradas']}\n")
            print(f"Resultado:\n{caso['resultado']}\n")
            print(f"Gemini:\n{caso['gemini']}\n")
            print("----------------------------\n")
            
        print(f"Total pruebas:\n{exec_res['total']}\n")
        print(f"Pruebas aprobadas:\n{exec_res['aprobadas']}\n")
        print(f"Pruebas fallidas:\n{exec_res['fallidas']}")

preparar = Preparar()
ejecutar = Ejecutar()
validar = Validar()

# Conexión del grafo
preparar - "run" >> ejecutar
ejecutar - "validate" >> validar

# Crear y ejecutar el flujo
flow = Flow(start=preparar)
flow.run({})
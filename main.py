from pocketflow import Node, Flow
from utils import call_llm
import json

def multiplicar(a,b):
    return a * b

class Preparar(Node):
    def prep(self, shared):
        print("Generando casos de prueba con Gemini...")
        prompt = """
            Genera 10 casos de prueba para una función que suma dos números enteros.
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
            
            # Guardamos cada caso ejecutado
            resultados.append({
                "entrada": (a, b),
                "resultado": res
            })
        return resultados
    
    def post(self, shared, prep_res, exec_res):
        # Guardamos la lista de resultados en shared
        shared["ejecuciones"] = exec_res
        return "validate"

ESTUDIANTES = {"123":"Alejandro Maldonado",
               "252":"Meridel Calderon",
               "432":"Alejandra Garay",
               "524":"Julian Davila",
               "165":"Santiago Garxzon"}

ASIGANTIRAS = ["Logica computacional",
               "Introduccion a la ingenieria de datos",
               "Calculo diferencial",
               "Algebra lineal"]

def buscar_estudiantes(documento):
    return ESTUDIANTES.get(documento, None)

def validar_notas(valor):
    try:
        nota = float(valor)
        return 0 <= nota <= 5
    except ValueError:
        return False
    
def validar_asistencia(valor):
    try:
        asistencia = float(valor)
        return 0 <= asistencia <= 100
    except ValueError:
        return False
    
def calcular_estado(notas, asistencia):
    promedio = sum(notas) / len(notas)

    if asistencia < 80:
        return promedio, "Reprobo por inasostecia", "red"
    elif promedio >= 3.0:
        return promedio, "Aprobado", "green"
    else:
        return promedio, "Reprobo por nota", "red"

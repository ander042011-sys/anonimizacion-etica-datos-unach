Python 3.15.3 (tags/v3.15.3:3c3c05e, Dec  8 2026, 12:38:11) [MSC v.1952 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
"""
Actividad Autónoma 5 - Cultura Digital y Sociedad (UNACH)
Tema: Implementación de Técnicas de Anonimización de Datos (k-Anonimato y Privacidad Diferencial)
Normativas de referencia: GDPR (Art. 4, 25, 32) y CCPA.
"""

import pandas as pd
import numpy as np

# ==============================================================================
# 1. CREACIÓN DEL DATASET SIMULADO (DATOS SENSIBLES DE PACIENTES/CLIENTES)
# ==============================================================================
datos_originales = {
    'Nombre': ['Ana Pérez', 'Luis Gómez', 'Carlos Ruiz', 'María Loja', 
               'Elena Mora', 'Jorge Silva', 'Sofía Díaz', 'Pedro Cruz'],
    'Cedula': ['1710023451', '0602345678', '1723456789', '0609876543',
               '1711223344', '0605544332', '1719988776', '0601122334'],
    'Edad':,
    'Codigo_Postal': ['170102', '170105', '060101', '060104', 
                      '170108', '170109', '060107', '060109'],
    'Genero': ['F', 'M', 'M', 'F', 'F', 'M', 'F', 'M'],
    'Salario_Mensual':,
    'Diagnostico': ['Hipertensión', 'Diabetes', 'Asma', 'Hipertensión',
                    'Gastritis', 'Diabetes', 'Migraña', 'Asma']
}

df_original = pd.DataFrame(datos_originales)

print("=== DATASET ORIGINAL (CON RIESGO DE REIDENTIFICACIÓN) ===")
print(df_original)
print("\n" + "="*70 + "\n")


# ==============================================================================
# 2. TÉCNICA 1: SUPRESIÓN Y k-ANONIMATO (Sweeney, 2002)
# ==============================================================================
df_kanonimo = df_original.copy()

# Paso A: Supresión de identificadores directos
df_kanonimo = df_kanonimo.drop(columns=['Nombre', 'Cedula'])

# Paso B: Generalización de 'Edad' en rangos decenales
def generalizar_edad(edad):
    if 20 <= edad < 30:
        return '20-29'
...     elif 30 <= edad < 40:
...         return '30-39'
...     elif 40 <= edad < 50:
...         return '40-49'
...     else:
...         return '50-59'
... 
... df_kanonimo['Edad'] = df_kanonimo['Edad'].apply(generalizar_edad)
... 
... # Paso C: Generalización de 'Codigo_Postal' (solo provincia: 2 primeros dígitos)
... df_kanonimo['Codigo_Postal'] = df_kanonimo['Codigo_Postal'].str[:2] + '****'
... 
... # Paso D: Generalización de 'Genero' para asegurar grupos de tamaño >= 2
... df_kanonimo['Genero'] = '*'
... 
... # Verificación matemática de k-Anonimato
... grupos_equivalencia = df_kanonimo.groupby(['Edad', 'Codigo_Postal', 'Genero']).size()
... k_minimo = grupos_equivalencia.min()
... 
... print(f"=== DATASET CON k-ANONIMATO APLICADO (k = {k_minimo}) ===")
... print(df_kanonimo[['Edad', 'Codigo_Postal', 'Genero', 'Diagnostico']])
... print(f"\nVerificación de clases de equivalencia (cada grupo tiene al menos {k_minimo} registros):")
... print(grupos_equivalencia)
... print("\n" + "="*70 + "\n")
... 
... 
... # ==============================================================================
... # 3. TÉCNICA 2: PRIVACIDAD DIFERENCIAL (Dwork, 2006)
... # ==============================================================================
... def privacidad_diferencial_media(serie_datos, sensibilidad, epsilon):
...     media_real = np.mean(serie_datos)
...     escala_laplace = sensibilidad / epsilon
...     ruido = np.random.laplace(loc=0.0, scale=escala_laplace)
...     return media_real + ruido
... 
... np.random.seed(42)
... n_registros = len(df_original)
... rango_salarios = 3000 - 400
... sensibilidad_media = rango_salarios / n_registros
... epsilon = 0.5
... 
... salario_promedio_real = df_original['Salario_Mensual'].mean()
... salario_promedio_privado = privacidad_diferencial_media(
...     df_original['Salario_Mensual'], 
...     sensibilidad=sensibilidad_media, 
...     epsilon=epsilon
... )
... 
... print("=== RESULTADOS DE PRIVACIDAD DIFERENCIAL (MECANISMO DE LAPLACE) ===")
... print(f"Salario promedio real (sin protección):      ${salario_promedio_real:.2f}")
... print(f"Salario promedio con Privacidad Diferencial: ${salario_promedio_privado:.2f} (epsilon = {epsilon})")
... print("Nota: El ruido agregado impide inferir el salario exacto de un individuo específico.")

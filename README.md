# Técnicas de Anonimización y Ética de Datos

**Universidad Nacional de Chimborazo (UNACH)**  
**Carrera:** Ciencia de Datos  
**Asignatura:** Cultura Digital y Sociedad — Actividad Autónoma 5  

## Descripción del Proyecto
Implementación práctica en Python de técnicas de anonimización de datos diseñadas para cumplir con normativas internacionales de protección de datos personales (**GDPR** y **CCPA**), evitando la reidentificación de individuos en conjuntos de datos sensibles.

## Técnicas Implementadas
1. **Supresión y k-Anonimato (Sweeney, 2002):**
   - Eliminación de identificadores directos (`Nombre`, `Cedula`).
   - Generalización de cuasi-identificadores (`Edad` agrupada por décadas, `Codigo_Postal` enmascarado a nivel provincial y supresión de `Genero`) garantizando clases de equivalencia con $k \ge 2$.
2. **Privacidad Diferencial (Dwork, 2006):**
   - Aplicación del **Mecanismo de Laplace** sobre variables numéricas (`Salario_Mensual`) con un presupuesto de privacidad $\epsilon = 0.5$ para publicar estadísticas agregadas protegiendo la identidad individual.

## Ejecución
1. Instalar librerías necesarias: `pip install pandas numpy`
2. Ejecutar el script: `python anonimizacion_datos.py`

## Bibliografía
* Dwork, C. (2006). *Differential privacy*. Springer.
* Sweeney, L. (2002). *k-Anonymity: A model for protecting privacy*.

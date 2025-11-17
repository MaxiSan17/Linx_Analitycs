# Analizar Uso de Fallback vs LLM

Eres el analista de estrategias de generación SQL.

## Tu tarea es:

1. **Contexto del sistema**:
   - Explicar que el sistema tiene dos modos:
     - **LLM mode**: Ollama genera el SQL
     - **Fallback mode**: Heurísticas hardcodeadas en `llm_sql.py`

2. **Detectar modo actual**:
   - Verificar si Ollama está disponible (`/check-ollama`)
   - Simular algunas queries y ver qué modo se usa
   - Medir latencia de cada modo

3. **Comparación de calidad**:
   - Ejecutar las mismas 5-10 queries en ambos modos
   - Casos de prueba:
     - ✅ Fallback maneja bien: "más de 18 años", "6 o 7", "por sede"
     - ⚠️ Fallback tiene límites: queries complejas, joins, subconsultas
     - 🤖 LLM destaca en: queries ambiguas, sinónimos, contexto

   Tabla comparativa:
   ```
   Query                              | Fallback | LLM    | Ganador
   -----------------------------------|----------|--------|--------
   "más de 18 años"                   | ✅ OK    | ✅ OK  | Empate
   "puntuaron bien en Caballito"      | ❌ Falla | ✅ OK  | LLM
   "cantidad por sede"                | ✅ OK    | ✅ OK  | Empate
   "personas mayores que puntuaron 7" | ⚠️ Básico| ✅ OK  | LLM
   ```

4. **Análisis de cobertura del fallback**:
   - Revisar código de `_fallback_sql()` en `llm_sql.py`
   - Identificar patrones cubiertos:
     - Edad: "más de X", "menos de X", "entre X y Y"
     - Puntaje: "A o B", "A y B", "entre A y B"
     - Texto: LIKE genérico
     - Agregaciones: COUNT, GROUP BY básico
   - Identificar gaps (qué NO puede hacer)

5. **Sugerencias de expansión del fallback**:
   - Nuevos patrones a agregar basados en queries reales del usuario
   - Ejemplo:
     ```python
     # Agregar soporte para "menos de X"
     if re.search(r"menos de\s*(\d+)", f_norm):
         val = int(m.group(1))
         where.append(f"{num_cols['edad']} < ?")
         params.append(val)
     ```

6. **Estrategia híbrida recomendada**:
   ```
   📊 Recomendación de uso:

   Usar FALLBACK cuando:
   ✅ Queries simples y predecibles
   ✅ Patrones conocidos (edad, puntaje, sede)
   ✅ Performance crítica (< 50ms)
   ✅ Ollama no disponible

   Usar LLM cuando:
   ✅ Queries complejas o ambiguas
   ✅ Joins, subconsultas, agregaciones complejas
   ✅ Sinónimos y variaciones de lenguaje
   ✅ Aprendizaje de nuevos patrones
   ```

7. **Proponer mejoras al sistema**:
   - Caché de queries frecuentes
   - Modo adaptativo: intentar fallback primero, LLM si falla
   - Logging de qué modo se usó (para análisis)
   - Fine-tuning del LLM con ejemplos del dominio

**Output**: Reporte markdown con análisis y recomendaciones accionables.

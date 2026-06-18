<!-- AUTOGENERADO por build_lessons.py — NO EDITAR A MANO -->
# 🪦 Lecciones del Idea Graveyard

_1 idea(s) enterrada(s). Regenerá con `python build_lessons.py`._

## Índice

| Proyecto | Fecha | Dominio | Causa de muerte | Métrica |
|----------|-------|---------|-----------------|---------|
| [Andross Betting Bot](postmortems/2026-06_andross-betting-bot.md) | 2026-06 | sports-betting, data-modeling | La línea de la casa ya incorpora el hit rate histórico del jugador, así que la señal del modelo era casi idéntica a la del mercado. | AUC 0.54 (≈azar) en train y holdout |

## ⚠️ Advertencias transferibles

- Desconfiá de los mercados eficientes (apuestas, cripto, day-trading, 'ingresos pasivos'): si hay pros con mejores datos, tu edge probablemente ya está priceado.  
  ↳ _Andross Betting Bot (2026-06)_
- Buscar 'el sub-mercado que sí funciona' después de un resultado negativo es cherry-picking aplicado a vos mismo: si cortás suficiente, el ruido parece señal.  
  ↳ _Andross Betting Bot (2026-06)_
- ROI y win-rate positivos sobre muestra chica pueden ser varianza inicial; exigí una métrica de discriminación (AUC) distinguible de cero antes de creer en el edge.  
  ↳ _Andross Betting Bot (2026-06)_
- Un modelo más sofisticado sobre los MISMOS datos públicos choca contra el mismo techo: más ML no compra información que no tenés.  
  ↳ _Andross Betting Bot (2026-06)_

## 📚 Lecciones por dominio

### data-modeling
- Validá la premisa falsable con un test out-of-sample ANTES de construir el sistema completo, no al final.  _(Andross Betting Bot)_
- En un mercado con profesionales e información mejor que la tuya, tu edge "obvio" ya está en el precio.  _(Andross Betting Bot)_
- Elegí de antemano la métrica que NO se puede explicar por varianza (acá el AUC), y separala del ruido (ROI/win-rate dependen de muestra y período).  _(Andross Betting Bot)_
- El cuello de botella suele ser la información disponible, no la sofisticación del modelo.  _(Andross Betting Bot)_

### sports-betting
- Validá la premisa falsable con un test out-of-sample ANTES de construir el sistema completo, no al final.  _(Andross Betting Bot)_
- En un mercado con profesionales e información mejor que la tuya, tu edge "obvio" ya está en el precio.  _(Andross Betting Bot)_
- Elegí de antemano la métrica que NO se puede explicar por varianza (acá el AUC), y separala del ruido (ROI/win-rate dependen de muestra y período).  _(Andross Betting Bot)_
- El cuello de botella suele ser la información disponible, no la sofisticación del modelo.  _(Andross Betting Bot)_

## 🎯 ¿Qué me suele mover? (objective_was)

- **brand**: 1 █
- **learning**: 1 █
- **fun**: 1 █

_(útil para ver si lo que me mueve —money/brand/learning/fun— se cumple o si arranco proyectos por una razón y los cierro por otra.)_

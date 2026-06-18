---
project: Andross Betting Bot
date_closed: 2026-06
domain: [sports-betting, data-modeling]
status: closed
verdict: Sin edge demostrable contra un mercado eficiente; cerrado como producto de apuestas.
cause_of_death: La línea de la casa ya incorpora el hit rate histórico del jugador, así que la señal del modelo era casi idéntica a la del mercado.
metric_that_killed_it: AUC 0.54 (≈azar) en train y holdout
key_lessons:
  - Validá la premisa falsable con un test out-of-sample ANTES de construir el sistema completo, no al final.
  - En un mercado con profesionales e información mejor que la tuya, tu edge "obvio" ya está en el precio.
  - Elegí de antemano la métrica que NO se puede explicar por varianza (acá el AUC), y separala del ruido (ROI/win-rate dependen de muestra y período).
  - El cuello de botella suele ser la información disponible, no la sofisticación del modelo.
skills_gained:
  - Claude Code y ciclo completo idea→build→datos→medición→decisión
  - Git, GitHub y GitHub Pages
  - Consumo de APIs (The Odds API, ESPN) y pipelines de datos
  - Separación front/back y tracker público
  - Modelado estadístico (Dixon-Coles, calibración isotónica, backtesting, Wilson CI, AUC)
transferable_warnings:
  - "Desconfiá de los mercados eficientes (apuestas, cripto, day-trading, 'ingresos pasivos'): si hay pros con mejores datos, tu edge probablemente ya está priceado."
  - "Buscar 'el sub-mercado que sí funciona' después de un resultado negativo es cherry-picking aplicado a vos mismo: si cortás suficiente, el ruido parece señal."
  - "ROI y win-rate positivos sobre muestra chica pueden ser varianza inicial; exigí una métrica de discriminación (AUC) distinguible de cero antes de creer en el edge."
  - "Un modelo más sofisticado sobre los MISMOS datos públicos choca contra el mismo techo: más ML no compra información que no tenés."
objective_was: [brand, learning, fun]
---

# Postmortem — Andross Betting Bot

**Estado:** Cerrado · **Período:** ~abr–jun 2026 · **Veredicto:** Sin edge demostrable. Cerrado como producto de apuestas.

---

## La idea

Un sistema en Python que escaneara props de jugadores (NBA, MLB, WNBA) y mercados de soccer (Mundial 2026) buscando *value bets* — apuestas donde mi modelo estimara una probabilidad mayor a la implícita en la cuota de la casa. El objetivo final no era apostar yo: era **monetizar una marca de contenido** construida sobre un track record transparente, contrastando con los "cappers" que muestran solo sus aciertos.

Lo que me atraía: usar estadística, modelos y automatización para encontrar valor donde nadie estaba mirando. Me parecía una buena idea, y divertida de probar.

## Qué construí

- `betting_bot_v2.py` — scanner de props con modelo de probabilidad (hit rate histórico ponderado season/reciente + ajuste por consistencia), tiers, Kelly sizing, alertas a Telegram.
- `world_cup.py` — modelo Dixon-Coles + blend de mercado para el Mundial (Unders / BTTS No).
- `auto_grader.py` + `soccer_grader.py` — grading automático vía box scores de ESPN.
- `backtester_v3.py` — backtesting sobre partidos históricos.
- Tracker público en GitHub Pages con recibos, timestamps y resultados (incluidas las pérdidas).
- Pipeline de datos (The Odds API, ESPN API), infra de repos privado/público, scripts de scan/grade/sync.

Técnicamente: aprendí Claude Code, GitHub, GitHub Pages, separación front/back, manejo de APIs, y el ciclo completo de un proyecto de datos.

## La hipótesis

Que el hit rate histórico de un jugador contra una línea, bien ponderado, podía predecir resultados **mejor que el mercado**, lo suficiente para superar el margen de la casa (~52% breakeven) y dejar ROI positivo de forma repetible.

## Qué dijeron los datos

Tras ~340 apuestas resueltas, sometí el ledger a tests honestos:

- **ROI global:** +2.1% sobre 340 bets. Parecía vivo, pero el breakeven (52.1%) caía DENTRO del intervalo de confianza Wilson 95% [48.2%–58.8%] → **edge no distinguible de cero**.
- **Régimen:** +13.7% ROI en el período temprano vs −13.9% en los últimos 30 días. Toda la ganancia estaba cargada al frente — firma de varianza positiva inicial, no de skill estable.
- **Test decisivo — AUC del modelo (real_prob vs resultado):** split temporal 60/40.
  - TRAIN: AUC = 0.54
  - HOLDOUT: AUC = 0.54
  - (0.50 = azar; >0.55 = señal débil). **El modelo apenas separaba ganadores de perdedores, ni siquiera in-sample.**
- **Calibración out-of-sample:** la isotónica colapsó casi todo el holdout a un bucket de ~62% que en la realidad ganaba ~45% → el modelo se creía mucho más certero de lo que era.
- **Por mercado, out-of-sample:** ni Points (−6.2%) ni Rebounds (n=11, ruido) ni la combinación (−3.0%) mostraron edge distinguible de cero. El +13%/+21% que habían parecido prometedores eran el período temprano (varianza).

## Por qué falló — la razón de fondo

No fue un error de implementación. Falló porque **los mercados de apuestas son extremadamente eficientes**:

1. La línea de la casa **ya incorpora** el hit rate histórico del jugador. Mi señal y la del mercado eran casi la misma → AUC ~0.5. No estaba viendo algo que nadie veía; estaba redescubriendo lo que el precio ya reflejaba.
2. Encima de eso, el margen de la casa (el vig) exige vencer al mercado *con holgura* solo para empatar.
3. La gente que sí tiene edge usa datos que yo no tenía (movimiento de líneas en vivo, datos propietarios, ejecución rápida) — y cuando ganan, las casas los limitan.

Un modelo más sofisticado (ML, redes) entrenado sobre los **mismos datos públicos** habría chocado contra el mismo techo. El cuello de botella no era el modelo: era la información.

## Qué haría distinto / qué aprendí a buscar

- **Validar la premisa antes de construir el sistema completo.** El test de AUC sobre datos out-of-sample costaba días y respondía la pregunta de fondo. Lo hice al final; debió ir casi al principio (aunque hacía falta volumen de bets para tenerlo).
- **Desconfiar de los mercados eficientes.** Si un mercado tiene participantes profesionales con incentivos fuertes y mejores datos que yo, mi edge "obvio" probablemente ya está en el precio. Esto aplica fuera de apuestas: cripto, day-trading, "ingresos pasivos".
- **Separar la métrica decisiva del ruido.** ROI y win rate dependían de la muestra y del período. El AUC no — era la prueba limpia. La próxima vez, identifico *primero* cuál es la métrica que no se puede explicar por varianza.
- **Ojo con el cherry-picking aplicado a uno mismo.** El impulso de buscar "el sub-mercado que sí funciona" tras un resultado negativo es exactamente el sesgo del vende-humo. Si cortas suficientes veces, encuentras ruido que parece señal.

## Qué me llevo (no fue tiempo perdido)

- **Habilidades técnicas reales:** Claude Code, Git/GitHub, GitHub Pages, APIs, front/back, pipelines de datos, modelado estadístico (Dixon-Coles, calibración, backtesting).
- **El ciclo completo:** idea → construcción → datos → medición honesta → decisión. Cerré el loop, que es lo que la mayoría no hace.
- **Disciplina de matar mi propia tesis con evidencia.** Corrí el test que podía destruir lo que quería que fuera verdad, y acepté el resultado. Esa es la habilidad más transferible de todas.
- **Una lección de mercados** que me ahorra dinero y tiempo futuros: dónde NO hay edge fácil. Pagada con tiempo, no con bankroll.

## Lo que sobrevive

La infraestructura de transparencia (tracking honesto, recibos públicos, grading) es reutilizable. Si en algún momento retomo la idea de marca/contenido, el ángulo honesto sería *educativo* ("cómo se valida de verdad un modelo y por qué casi ninguno tiene edge"), no de venta de picks — usando este mismo postmortem como prueba de credibilidad.

---

*Causa de muerte: mercado eficiente. Hora de la muerte: AUC = 0.54, dos veces.*

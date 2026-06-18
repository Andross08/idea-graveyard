# 🪦 Idea Graveyard

Un registro honesto de proyectos que probé, medí y cerré.

Esto no es donde van las ideas a morir — es donde queda mi criterio registrado. Cada documento captura una hipótesis, qué construí, qué dijeron los datos, por qué funcionó o no, y qué aprendí a buscar la próxima vez. Una idea que muere documentada deja aprendizaje; una que muere en silencio se repite.

> "Probarlo rigurosamente y concluir" no es lo mismo que "saltar de idea en idea". Lo primero es cómo se construye criterio. Lo segundo es dispersión.

## Reglas

1. Una idea se cierra **con datos**, no por aburrimiento. Si no hay una métrica que la mate, no está lista para enterrarse — está lista para medirse.
2. Cada postmortem incluye **la razón de fondo** del fracaso, no solo "no funcionó".
3. Cada postmortem termina con **qué me llevo**. Si no hay aprendizaje, el postmortem está incompleto.
4. Lo honesto se publica. Un fracaso bien documentado vale más, como portfolio, que un éxito sin pruebas.

## Cómo funciona

- Cada idea cerrada vive en `postmortems/` como un `.md` con front matter YAML (ver `_template.md`).
- `build_lessons.py` recorre los postmortems y regenera `lessons.md` — el índice + las conclusiones cruzadas. **No edites `lessons.md` a mano.**

```
python build_lessons.py
```

## Ideas enterradas

| Fecha | Proyecto | Causa de muerte | Aprendizaje clave |
|-------|----------|-----------------|-------------------|
| 2026-06 | Andross Betting Bot | Mercado eficiente (AUC ≈ 0.5) | Los mercados con profesionales y mejores datos ya tienen tu edge "obvio" en el precio |

## Plantilla

Copiá `_template.md` a `postmortems/AAAA-MM_nombre.md` para cada idea nueva que se cierre, completá el front matter y corré `build_lessons.py`.

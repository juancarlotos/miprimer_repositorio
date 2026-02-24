# Introduction to GitHub

<img src="https://octodex.github.com/images/Professortocat_v2.png" align="right" height="200px" />

Hey @juancarlotos!

Mona here. I'm done preparing your exercise. Hope you enjoy! 💚

Remember, it's self-paced so feel free to take a break! ☕️

[![](https://img.shields.io/badge/Go%20to%20Exercise-%E2%86%92-1f883d?style=for-the-badge&logo=github&labelColor=197935)](https://github.com/juancarlotos/miprimer_repositorio/issues/1)

---

&copy; 2025 GitHub &bull; [Code of Conduct](https://www.contributor-covenant.org/version/2/1/code_of_conduct/code_of_conduct.md) &bull; [MIT License](https://gh.io/mit)


## ¿Se puede buscar eventos de un calendario público y llevarlos a una tabla?

Sí. Se añadió un script de ejemplo en `scripts/calendar_to_table.py` que:

1. Lee un calendario público en formato `.ics`.
2. Filtra los eventos de un día específico (`YYYY-MM-DD`).
3. Imprime una tabla en Markdown.
4. Opcionalmente exporta el resultado a CSV.

### Uso

```bash
python3 scripts/calendar_to_table.py "https://tucalendario/publico.ics" "2026-02-24" --csv eventos.csv
```

Si no hay eventos ese día, el script lo indica en consola.

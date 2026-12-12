# Solar-botDune

- Developer: Dara Fadli (Depok).
- Offline daily solar yield calculator; Python 3.8+, standard library only.
- Run: `python app.py --capacity-kw 5 --sun-hours 4`
- Output: `{"daily_kwh": 17.2}`
- Optional: `--loss-percent 20` (default: 14).
- Use full option names; abbreviated flags are rejected.
- Formula: capacity (kW) × peak-sun-hours × (1 − losses / 100).
- Peak-sun-hours represent equivalent full-strength sunlight, not daylight duration.
- Requires positive capacity, 0–24 sun hours, and 0–100% losses.
- Rejects non-finite inputs and overflowing estimates.
- Rough estimate only; no weather feeds, battery modeling, or live monitoring.
- Tests: `python -m unittest -v` (deterministic under `TZ=UTC`; no file I/O).

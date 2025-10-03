# Ex2 - Punto de reorden (ROP) con stock de seguridad

Contenido:
- domain.py  -> lógica: `reorder_point(daily_demand, lead_time_days, sigma_demand, z) -> int`
- test_domain.py -> pruebas unitarias con `unittest`
- app.py -> interfaz Streamlit con botón "Run tests"

Cómo ejecutar:
1. Crear un entorno virtual e instalar Streamlit:
   python -m venv .venv
   . .venv/Scripts/activate
   pip install streamlit

2. Ejecutar la app:
   cd ex2
   streamlit run app.py

3. Ejecutar tests desde la terminal:
   cd ex2
   python -m unittest -v

Notas:
- lead_time_days se redondea hacia arriba (ceil) a días enteros.
- El resultado final es entero (ceil) y no negativo.

# Ex1 - Conversor de moneda con comisiones y redondeo bancario

Contenido:
- domain.py  -> lógica: `convert(amount, fx_rate) -> Decimal`
- test_domain.py -> pruebas unitarias con `unittest`
- app.py -> interfaz Streamlit con botón "Run tests"

Cómo ejecutar:
1. Crear un entorno virtual (opcional) e instalar dependencias:
   python -m venv .venv
   # Windows:
   . .venv/Scripts/activate
   # Linux/Mac:
   # source .venv/bin/activate
   pip install streamlit

2. Ejecutar la app:
   cd ex1
   streamlit run app.py

3. Ejecutar tests desde la terminal:
   cd ex1
   python -m unittest -v

Notas:
- Se usa Decimal y ROUND_HALF_EVEN para el redondeo bancario.
- Si el neto redondeado es < 1.00 se lanza ValueError('Below minimum payout').

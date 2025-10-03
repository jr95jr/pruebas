# Ex3 - Validador de contraseñas con reglas de negocio e i18n

Contenido:
- domain.py  -> lógica: `is_strong_password(pwd, username) -> bool`
- test_domain.py -> pruebas unitarias con `unittest`
- app.py -> interfaz Streamlit con botón "Run tests"

Cómo ejecutar:
1. Crear un entorno virtual e instalar Streamlit:
   python -m venv .venv
   . .venv/Scripts/activate
   pip install streamlit

2. Ejecutar la app:
   cd ex3
   streamlit run app.py

3. Ejecutar tests desde la terminal:
   cd ex3
   python -m unittest -v

Notas:
- Se normaliza texto con NFKD para comparar username sin acentos.
- Se rechazan contraseñas que contienen el username (insensible a mayúsculas).
- Se valida ausencia de repeticiones de 3+ caracteres idénticos consecutivos.

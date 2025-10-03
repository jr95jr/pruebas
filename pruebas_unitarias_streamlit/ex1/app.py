import streamlit as st
from io import StringIO
import unittest
from decimal import Decimal
from domain import convert

st.title("Conversor con comisión y redondeo bancario")

amount = st.number_input("Amount (origen)", min_value=0.0, value=100.0, step=1.0, format="%.2f")
fx_rate = st.number_input("FX rate (destino/origen)", min_value=0.0001, value=6.96, step=0.01, format="%.4f")

if st.button("Convertir"):
    try:
        out = convert(amount, fx_rate)
        st.success(f"Total destino: {out}")
    except Exception as e:
        st.error(str(e))

st.subheader("Pruebas unitarias")
if st.button("Run tests"):
    stream = StringIO()
    suite = unittest.defaultTestLoader.discover('.', pattern='test_*.py')
    runner = unittest.TextTestRunner(stream=stream, verbosity=2)
    result = runner.run(suite)
    st.text(stream.getvalue())
    st.write(f"Passed: {result.wasSuccessful()} | Ran: {result.testsRun} | Failures: {len(result.failures)} | Errors: {len(result.errors)}")

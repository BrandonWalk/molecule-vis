from visualize import plot
from compound_data import get_compound_data

import streamlit as st

st.title("Brandon Walker's Molecule Visualizer")
text_input = st.text_input("Enter Formula, PubChem CID, or Name", "Caffine")
if text_input.isnumeric():
    fig = plot(get_compound_data(text_input, "cid"))
    st.plotly_chart(fig)
else:
    try:
        cdata = get_compound_data(text_input, "name")
    except:
        cdata = get_compound_data(text_input, "formula")
    fig = plot(cdata)
    st.plotly_chart(fig)

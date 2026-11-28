import streamlit as st
import pandas as pd
from service import Service
import time

class TotalizarAtendimentosUI:
    def main():
        st.header("Atendimentos")
        data_inicio= st.date_input("Data início")
        data_fim = st.date_input("Data fim")
        if st.button("Totalizar"):
            if data_inicio > data_fim:
                st.error("A data de início tem que ser menor que a data final")
            else:
                total = Service.atendimento_totalizar(data_inicio, data_fim)
                if len(total) == 0:
                    st.warning("Nenhum atendimento encontrado")
                else:
                    df = pd.DataFrame(total, columns=["Profissional", "Total de Atendimentos"])
                    st.dataframe(df, hide_index=True)

                    st.bar_chart(df, x="Profissional", y="Total de Atendimentos")
                


            
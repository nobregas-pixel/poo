import streamlit as st
import pandas as pd
from service import Service
import time

class TotalizarMeusAtendimentosUI:
    def main():
        st.header("Atendimentos")
        data_inicio= st.date_input("Data início")
        data_fim = st.date_input("Data fim")
        if st.button("Totalizar"):
            if data_inicio > data_fim:
                st.error("A data de início tem que ser menor que a data final")
            else:
                total = Service.meusatendimento_totalizar(data_inicio, data_fim)
                if len(total) == 0:
                    st.warning("Nenhum atendimento encontrado")
                else:
                    df = pd.DataFrame(total, columns=["Serviço", "Total de Atendimentos"])
                    st.dataframe(df, hide_index=True)

                    st.bar_chart(df, x="Serviço", y="Total de Atendimentos")
                
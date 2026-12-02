import streamlit as st

st.set_page_config(
    page_title="Comprovante de Escolaridade",
    page_icon="📄",
    layout="wide"
)

st.markdown("""
<style>
.block-container {
    max-width: 1050px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.lugarh-title {
    color: #000097;
    font-size: 2.3rem;
    font-weight: 750;
    margin-bottom: .25rem;
}

.lugarh-subtitle {
    color: #666666;
    font-size: 1.05rem;
    margin-bottom: 1.5rem;
}

@media (max-width: 600px) {
    .block-container {
        padding-top: 1.2rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .lugarh-title {
        font-size: 1.8rem;
    }

    .lugarh-subtitle {
        font-size: 1rem;
    }
}
</style>
""", unsafe_allow_html=True)


# TÍTULO

st.markdown(
    '<div class="lugarh-title">Comprovante de Escolaridade</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lugarh-subtitle">'
    'Orientações para comprovação da escolaridade'
    '</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "Apresente um documento oficial que comprove sua **escolaridade "
    "ou formação concluída**."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Seu **nome** deve estar visível;
- O documento deve identificar a **instituição de ensino**;
- O **nível de escolaridade ou curso concluído** deve estar identificado;
- O documento deve comprovar a **conclusão** da formação;
- Todas as informações devem estar **completas e legíveis**.
""")


# DOCUMENTOS ACEITOS

st.markdown("#### Quais documentos podem ser apresentados?")

st.write(
    "Conforme sua escolaridade ou formação, você pode apresentar:"
)

st.markdown("""
- **Diploma**;
- **Certificado de conclusão**;
- **Histórico escolar**, desde que comprove a conclusão;
- **Declaração de conclusão**, emitida pela instituição de ensino;
- Outro documento oficial emitido pela instituição que comprove a formação concluída.
""")



# DIFERENÇA PARA COMPROVANTE DE MATRÍCULA

st.warning(
    "Este campo é destinado à comprovação de uma **escolaridade ou formação "
    "já concluída**. Não envie apenas um Comprovante de Matrícula ativa, "
    "pois ele não comprova a conclusão da formação."
)
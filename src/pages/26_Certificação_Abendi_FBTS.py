import streamlit as st

st.set_page_config(
    page_title="Certificação ABENDI / FBTS",
    page_icon="📜",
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
    '<div class="lugarh-title">Certificação ABENDI / FBTS</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lugarh-subtitle">'
    'Orientações para o envio de certificações técnicas'
    '</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "Caso este documento seja solicitado no seu processo, envie a "
    "**certificação ABENDI ou FBTS correspondente à sua qualificação profissional**."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Seu **nome** deve estar visível;
- O **tipo de certificação** deve estar identificado;
- Confira o **nível da qualificação**, quando aplicável;
- O **número de registro ou certificação** deve estar legível, quando houver;
- A **data de emissão** deve estar visível;
- Confira a **validade da certificação**, quando houver;
- O documento deve estar **completo e legível**, sem informações cortadas.
""")


# EXEMPLOS

st.markdown("#### Exemplos de certificações")

st.write(
    "Dependendo da atividade e dos requisitos da vaga, podem ser solicitadas "
    "certificações relacionadas a:"
)

st.markdown("""
- **Ensaios Não Destrutivos (END)**;
- **Partículas Magnéticas**;
- **Líquido Penetrante**;
- **Ultrassom**;
- **Ensaio Visual**;
- **Radiografia**;
- **Inspetor de Soldagem**;
- **Inspetor de Dutos**;
- Outras qualificações técnicas relacionadas à **ABENDI** ou **FBTS**.
""")


# NÃO POSSUI

st.markdown("#### Não possui certificação ABENDI ou FBTS?")

st.write(
    "Essas certificações são aplicáveis apenas a determinadas funções. "
    "Caso o campo apareça no seu processo e você não possua a certificação, "
    "entre em contato com a **equipe de RH** para verificar a exigência."
)

st.warning(
    "Não envie um certificado de outro curso apenas para preencher este campo. "
    "Certificados de outras formações devem ser enviados no campo correspondente "
    "do Lugarh."
)
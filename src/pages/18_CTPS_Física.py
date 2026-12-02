import streamlit as st

st.set_page_config(
    page_title="CTPS Física",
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

.image-placeholder {
    border: 2px dashed #9aa4b2;
    border-radius: 10px;
    padding: 22px;
    text-align: center;
    color: #59636e;
    background: #f6f8fa;
    margin: 12px 0 20px 0;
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
    '<div class="lugarh-title">CTPS Física</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lugarh-subtitle">'
    'Orientações para o envio da Carteira de Trabalho física'
    '</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "Neste campo, envie uma foto da **página de identificação da sua CTPS física**, "
    "onde aparecem os dados da Carteira de Trabalho."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- A página deve aparecer **completa e legível**;
- O **número da CTPS** deve estar visível;
- A **série** do documento deve estar visível;
- Os dados de identificação do titular devem estar legíveis;
- Evite reflexos, sombras ou partes cortadas.
""")


# QUAL PÁGINA ENVIAR

st.markdown("#### Qual página devo enviar?")

st.write(
    "Localize na sua Carteira de Trabalho física a página que apresenta "
    "seus **dados de identificação, número e série da CTPS**."
)


# REGISTROS PROFISSIONAIS

st.warning(
    "Neste campo, envie a **página de identificação da CTPS física**. "
    "As páginas com registros de vínculos profissionais devem ser enviadas "
    "separadamente em **CTPS - Todos os Registros**."
)
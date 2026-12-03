import streamlit as st


st.set_page_config(
    page_title="Uniforme",
    page_icon="👕",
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
    '<div class="lugarh-title">Uniforme</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "Este campo é destinado aos **Aprendizes**. Informe no Lugarh os tamanhos "
    "correspondentes às peças do uniforme que serão disponibilizadas."
)


# CHECKLIST

st.markdown("### O que conferir antes de preencher:")

st.markdown("""
Informe sua numeração para:

- **Camisa:** tamanhos numéricos, como **3, 4, 5...**;
- **Calça:** numeração como **40, 41, 42...**;
- **Bota:** informe a **numeração do calçado** que você utiliza.
""")


# REFERÊNCIA

st.markdown("#### Está em dúvida sobre o tamanho?")

st.write(
    "Antes de preencher o formulário, confira as medidas de uma peça que "
    "você já utiliza confortavelmente ou tire suas medidas com uma fita métrica."
)


# AVISO FINAL

st.warning(
    "Revise os tamanhos informados antes de finalizar. Essas informações "
    "serão utilizadas para disponibilizar o uniforme no tamanho indicado."
)
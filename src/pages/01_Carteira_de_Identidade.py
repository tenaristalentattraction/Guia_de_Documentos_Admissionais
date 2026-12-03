import streamlit as st

st.set_page_config(
    page_title="Carteira de Identidade",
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
    '<div class="lugarh-title">Carteira de Identidade</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "Apresente imagens da **frente e do verso** da sua Carteira de Identidade."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Todos os dados devem estar **legíveis**;
- Evite fotos com reflexos, sombras ou baixa resolução;
- Nenhuma informação ou parte do documento deve estar cortada;
- O número do documento deve aparecer completo, incluindo o dígito.
""")


# EXEMPLOS DE DOCUMENTOS

st.markdown("#### Exemplos de Carteira de Identidade")

st.write(
    "O formato do documento pode variar. Utilize os modelos abaixo como "
    "referência para identificar a **frente e o verso** da sua Carteira de Identidade."
)

st.image(
        "src/assets/tutoriais/carteira_de_identidade.png",
        use_container_width=True
    )


# CONFERÊNCIA DOS DADOS PREENCHIDOS

st.subheader("Confira também os dados preenchidos no Lugarh")

st.write(
    "Além de anexar as imagens, alguns dados do documento precisam ser "
    "preenchidos. Antes de finalizar, compare as informações digitadas "
    "com as que aparecem na sua Carteira de Identidade."
)

st.markdown("""
Confira:

- **Número do documento com dígito**;
- **Data de expedição**;
- **Órgão emissor**;
- **UF de emissão**.
""")

st.warning(
    "Os dados preenchidos no Lugarh devem corresponder às informações "
    "do documento anexado. Revise tudo antes de finalizar o envio."
)
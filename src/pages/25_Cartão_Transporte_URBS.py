import streamlit as st

st.set_page_config(
    page_title="Cartão Transporte URBS",
    page_icon="🚌",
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
    '<div class="lugarh-title">Cartão Transporte URBS</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lugarh-subtitle">'
    'Orientações para o envio do cartão de transporte'
    '</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "Apresente uma imagem do seu **Cartão Transporte** utilizado "
    "para o transporte público."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- O cartão deve aparecer **completo** na imagem;
- As informações do cartão devem estar **nítidas e legíveis**;
- Nenhuma parte do cartão deve estar cortada;
- Evite reflexos, sombras ou objetos cobrindo o cartão;
- Confira se o cartão enviado está **em sua titularidade**.
""")

# COMO ENVIAR

st.markdown("#### Como enviar")

st.write(
    "Fotografe o cartão em um local bem iluminado e envie a imagem "
    "completa no Lugarh."
)

st.warning(
    "Envie a **imagem do cartão**. Não envie apenas o número do cartão "
    "digitado ou informações escritas à mão."
)
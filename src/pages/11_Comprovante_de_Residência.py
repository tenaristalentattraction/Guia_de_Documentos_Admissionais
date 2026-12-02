import streamlit as st

st.set_page_config(
    page_title="Comprovante de Residência",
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
    '<div class="lugarh-title">Comprovante de Residência</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lugarh-subtitle">'
    'Orientações para o envio do documento'
    '</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "Apresente um comprovante que permita identificar claramente seu "
    "**endereço completo, incluindo o CEP**."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- O **endereço completo** deve estar visível;
- O **CEP** deve aparecer no documento;
- As informações devem estar **completas e legíveis**;
- Nenhuma informação importante deve estar cortada.
""")


# COMPROVANTES ACEITOS

st.markdown("#### Quais comprovantes podem ser enviados?")

st.write(
    "Você pode apresentar documentos que contenham seu endereço completo, como:"
)

st.markdown("""
- **Conta de energia elétrica**;
- **Conta de água**;
- **IPTU**;
- **Faturas ou correspondências** que apresentem o endereço completo e o CEP.
""")


# DADOS PREENCHIDOS NO LUGARH

st.subheader("Confira também os dados preenchidos no Lugarh")

st.write(
    "Além de anexar o comprovante, os dados do endereço precisam ser "
    "preenchidos no formulário. Utilize as informações correspondentes "
    "ao endereço apresentado no documento."
)

st.markdown("""
Confira:

- **CEP**;
- **Tipo Logradouro (Rua, Avenida, Rodovia etc.)**;
- **Logradouro**;
- **Número**;
- **Complemento**;
- **Bairro/Distrito**;
- **Cidade/UF**.
""")

st.warning(
    "Antes de finalizar, confira se o endereço preenchido no Lugarh "
    "corresponde ao endereço apresentado no comprovante anexado."
)
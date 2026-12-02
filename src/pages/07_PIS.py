import streamlit as st

st.set_page_config(
    page_title="PIS",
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

[data-testid="stPageLink"] a {
    font-size: 1.1rem !important;
    font-weight: 600 !important;
    padding: 10px 14px !important;
    border: 1px solid #dbe2f0 !important;
    border-radius: 10px !important;
    background-color: #f3f6fd !important;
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
    '<div class="lugarh-title">PIS</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lugarh-subtitle">'
    'Orientações para localizar e informar o número do PIS'
    '</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "Para a admissão, será necessário **anexar um comprovante** e também "
    "**informar o número do PIS** no formulário do Lugarh."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Seu nome e o número de identificação devem estar legíveis no comprovante;
- Confira se o número informado no formulário é o mesmo apresentado no documento.
""")


# ONDE ENCONTRAR

st.markdown("#### Onde encontrar o número do PIS?")

st.write(
    "O número do PIS pode estar disponível em diferentes documentos "
    "e aplicativos."
)

st.markdown("""
Você pode procurá-lo em:

- **Cartão Cidadão**;
- **Extrato do FGTS**;
- **Aplicativo FGTS**;
- **Aplicativo CAIXA Benefícios Sociais**;
- **Extrato CNIS**.
""")


# PRIMEIRO EMPREGO / NÃO LOCALIZOU

st.markdown("#### É seu primeiro emprego ou não encontrou o número?")

st.write(
    "Consulte o CNIS seguindo o passo a passo abaixo. Caso não exista "
    "um número cadastrado, envie no Lugarh o **print da mensagem apresentada** "
    "na consulta."
)

# CNIS

st.markdown("#### Consultando pelo CNIS")

st.write(
    "Preparamos um passo a passo específico para ajudar você a consultar "
    "e emitir o CNIS."
)

st.page_link(
    "pages/05_CNIS.py",
    label="📄 Consultar passo a passo do CNIS"
)

# CONFERÊNCIA DO FORMULÁRIO

st.subheader("Confira também os dados preenchidos no Lugarh")

st.write(
    "Além de anexar o comprovante, você deverá preencher o campo "
    "**Número do PIS** no formulário."
)

st.warning(
    "Confira se o número digitado no Lugarh corresponde ao número apresentado "
    "no comprovante. Se estiver utilizando o CNIS, utilize o número identificado "
    "como **NIT**."
)
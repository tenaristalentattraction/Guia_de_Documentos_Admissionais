import streamlit as st


st.set_page_config(
    page_title="Documentos de Dependentes",
    page_icon="👪",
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
    font-size: 1.05rem !important;
    font-weight: 600 !important;
    padding: 8px 12px !important;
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
    '<div class="lugarh-title">Documentos de Dependentes</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "Os documentos solicitados podem variar conforme a **idade e a situação "
    "do dependente** cadastrado no Lugarh."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Todos os dados devem estar **legíveis**;
- Confira se o documento pertence ao **dependente correto**;
- As imagens devem estar **completas**;
- Evite fotos com reflexos, sombras ou baixa resolução.
- Consulte abaixo apenas as orientações dos documentos solicitados para o dependente.
""")


# ==================================================
# CARTEIRA DE IDENTIDADE
# ==================================================

with st.expander("🪪 Carteira de Identidade"):

    st.write(
        "Envie imagens da **frente e do verso** da Carteira de Identidade "
        "do dependente."
    )


    st.page_link(
        "pages/01_Carteira_de_Identidade.py",
        label="📄 Ver orientação completa sobre Carteira de Identidade"
    )


# ==================================================
# CPF
# ==================================================

with st.expander("📄 CPF"):

    st.write(
        "Envie um documento ou comprovante em que o **nome e o CPF "
        "do dependente** estejam visíveis."
    )

    st.page_link(
        "pages/24_CPF.py",
        label="📄 Ver orientação completa sobre CPF"
    )


# ==================================================
# CARTÃO SUS
# ==================================================

with st.expander("🏥 Cartão SUS"):

    st.write(
        "Apresente o **Cartão SUS do dependente**, físico ou digital, "
        "com o nome e o número do CNS visíveis."
    )

    st.page_link(
        "pages/02_Cartão_SUS.py",
        label="📄 Ver orientação completa sobre Cartão SUS"
    )


# ==================================================
# CERTIDÃO DE NASCIMENTO
# ==================================================

with st.expander("👶 Certidão de Nascimento"):

    st.write(
        "Quando solicitada, envie a documentação de vacinação do dependente."
    )

    st.markdown("""
Além do documento, confira as informações preenchidas no Lugarh:

- **Data da Emissão da Certidão de Nascimento**;
- **Declaração de Nascido Vivo (DNV)**.
""")

    st.warning(
        "As informações preenchidas devem corresponder aos dados "
        "da Certidão de Nascimento anexada."
    )

    st.page_link(
        "pages/03_Certidão_de_Nascimento.py",
        label="📄 Ver orientação completa sobre Certidão de Nascimento"
    )


# ==================================================
# CARTEIRA DE VACINAÇÃO
# ==================================================

with st.expander("💉 Carteira de Vacinação"):

    st.write(
        "Quando solicitada, envie a documentação de vacinação do dependente."
    )

    st.markdown("""
Se utilizar a carteira física:

- Envie a página em que aparece o **nome do dependente**;
- Envie também as páginas com os **registros de vacinação**.

Também é possível utilizar os registros disponíveis no **Meu SUS Digital**, quando disponíveis.
""")

    st.page_link(
        "pages/16_Carteira_de_Vacinação.py",
        label="📄 Ver orientação completa sobre Carteira de Vacinação"
    )


# AVISO FINAL

st.info(
"Os documentos e informações solicitados podem variar de acordo com o cadastro de cada dependente. "
" Envie todos os itens que aparecerem na lista do Lugarh."
)
import streamlit as st

st.set_page_config(
    page_title="Comprovante de CPF Regular",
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
    '<div class="lugarh-title">Comprovante de CPF Regular</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lugarh-subtitle">'
    'Orientações para consulta e envio do documento'
    '</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "Consulte a situação cadastral do seu CPF no site oficial da "
    "**Receita Federal** e envie o comprovante gerado no Lugarh."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Seu **nome** e **CPF** devem estar corretos e legíveis;
- Confira se a situação cadastral aparece como **REGULAR**;
- O comprovante deve estar **completo**, sem informações cortadas.
""")


# COMO CONSULTAR

st.markdown("#### Como consultar a situação do CPF")

with st.expander("🔎 Orientações para realizar a consulta"):

    st.markdown("""
**1.** Acesse a página oficial de **Comprovante de Situação Cadastral no CPF** da Receita Federal.
""")

    st.link_button(
        "🌐 Consultar situação do CPF",
        "https://servicos.receita.fazenda.gov.br/servicos/cpf/consultapublica.asp"
    )

    st.markdown("""
**2.** Informe seu **CPF** e sua **Data de Nascimento**, faça a verificação solicitada pelo site e clique em **Consultar**.
""")

    st.image(
        "src/assets/tutoriais/cpf_regular_01.png",
        use_container_width=True
    )

    st.markdown("""
**3.** Após a consulta, será apresentado o **Comprovante de Situação Cadastral no CPF**.
""")

    st.markdown("""
**4.** Confira se a situação cadastral aparece como **REGULAR** e salve 
ou tire um print completo do comprovante para enviar no Lugarh.
""")
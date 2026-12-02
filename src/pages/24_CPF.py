import streamlit as st

st.set_page_config(
    page_title="CPF",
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
    '<div class="lugarh-title">CPF</div>',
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
    "Neste campo, apresente um documento ou comprovante em que seu "
    "**nome e número do CPF** estejam visíveis."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Seu **nome** deve estar visível;
- O número do **CPF** deve aparecer completo e legível;
- O documento deve estar **completo**, sem informações cortadas.
""")


# DOCUMENTOS ACEITOS

st.markdown("#### O que pode ser apresentado?")

st.write(
    "Você pode utilizar um documento oficial em que o número do CPF "
    "esteja identificado ou emitir o **Comprovante de Inscrição no CPF**."
)


# COMO OBTER

st.markdown("#### Não possui um comprovante em mãos?")

st.write(
    "Você pode obter o **Comprovante de Inscrição no CPF** gratuitamente "
    "pelos serviços oficiais da Receita Federal."
)

with st.expander("📄 Orientações para obter o comprovante"):

    # ETAPA 1

    st.markdown("""
**1.** Acesse a página **Meu CPF** da Receita Federal.
""")

    # ETAPA 2

    st.markdown("""
**2.** Na área de serviços, procure a opção **Obter o cartão de CPF**.
""")

    # ETAPA 3

    st.markdown("""
**3.** Siga as orientações apresentadas pelo portal para gerar o documento.
""")
    # ETAPA 5

    st.markdown("""
**4.** Salve o comprovante ou tire um print completo e envie no **Lugarh**.
""")
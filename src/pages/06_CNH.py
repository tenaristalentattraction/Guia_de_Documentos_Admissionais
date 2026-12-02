import streamlit as st

st.set_page_config(
    page_title="CNH",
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
    '<div class="lugarh-title">CNH</div>',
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
    "Apresente sua **Carteira Nacional de Habilitação (CNH)**. "
    "Você pode utilizar a versão física ou digital do documento."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Todos os dados devem estar **legíveis**;
- A imagem não deve apresentar reflexos ou sombras;
- Nenhuma informação ou parte do documento deve estar cortada;
- Confira se o documento enviado corresponde à sua CNH.
""")


# CNH FÍSICA

st.markdown("#### CNH física")

st.write(
    "Se você possui a CNH física, utilize este modelo como referência:"
)

st.image(
    "src/assets/tutoriais/cnh_01.png",
    use_container_width=True
)


# CNH DIGITAL

st.markdown("#### CNH Digital")

st.write(
    "Você também pode apresentar a versão digital disponível no aplicativo "
    "**Carteira Digital de Trânsito (CDT)**."
)

with st.expander("📱 Orientações para acessar a CNH Digital"):

    st.markdown("""
**1.** Acesse o aplicativo **Carteira Digital de Trânsito (CDT)** e entre
com sua conta **gov.br**.
""")

    st.markdown("""
**2.** Na tela inicial, selecione a opção **Condutor**.
""")

    st.image(
        "src/assets/tutoriais/cnh_02.png",
        width=350
    )

    st.markdown("""
**3.** Em seguida, selecione **CNH** para acessar sua Carteira Nacional
de Habilitação digital.
""")

    st.image(
        "src/assets/tutoriais/cnh_03.png",
        width=350
    )

    st.markdown("""
**4.** Com a CNH Digital aberta, tire um print em que as informações
do documento estejam **completas e legíveis**.
""")


# CONFERÊNCIA DOS DADOS PREENCHIDOS

st.subheader("Confira também os dados preenchidos no Lugarh")

st.write(
    "Além de anexar a imagem, alguns dados da CNH precisam ser preenchidos. "
    "Antes de finalizar, compare as informações digitadas com as que aparecem "
    "no documento."
)

st.markdown("""
Confira:

- **Nº de Registro**;
- **Categoria**;
- **Validade**;
- **1ª Habilitação**;
- **Data de Emissão**;
- **Órgão Emissor**;
- **UF**.
""")

st.warning(
    "Os dados preenchidos no Lugarh devem corresponder às informações "
    "da CNH anexada. Revise tudo antes de finalizar o envio."
)


# NÃO POSSUI CNH

st.markdown("#### Não possui CNH?")

st.write(
    "Informe à **equipe de RH**. "
    "Caso não seja obrigatório no seu processo, a solicitação será retirada do sistema."
)
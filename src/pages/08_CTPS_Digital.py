import streamlit as st

st.set_page_config(
    page_title="CTPS Digital",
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
    '<div class="lugarh-title">CTPS Digital</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lugarh-subtitle">'
    'Orientações para obtenção e envio do documento'
    '</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "Apresente um print da sua **Carteira de Trabalho Digital** "
    "com seus dados de identificação visíveis."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Seu **nome** deve estar visível;
- Os dados apresentados na tela devem estar **completos e legíveis**;
- Nenhuma informação importante deve estar cortada;
- Confira se o print corresponde à sua **Carteira de Trabalho Digital**.
""")


# COMO ACESSAR

st.markdown("#### Como acessar a CTPS Digital")

st.write(
    "A Carteira de Trabalho Digital pode ser acessada pelo aplicativo "
    "utilizando sua conta **gov.br**."
)

with st.expander("📱 Orientações para acessar a CTPS Digital"):

    # ETAPA 1

    st.markdown("""
**1.** Abra o aplicativo **Carteira de Trabalho Digital** e selecione 
**Entrar com gov.br**.
""")

    st.image(
            "src/assets/tutoriais/CTPS_01.jpg",
        width=350
    )


    # ETAPA 2

    st.markdown("""
**2.** Entre com sua conta **gov.br**.
""")

    st.write(
        "Caso seja apresentada a tela de autorização para compartilhamento "
        "dos dados, role até o final e selecione **Autorizar**."
    )

    st.image(
        "src/assets/tutoriais/CTPS_02.jpg",
        width=350
    )


    # ETAPA 3

    st.markdown("""
**3.** Após o acesso, a Carteira de Trabalho Digital exibirá seus dados pessoais. 
Confira as informações apresentadas na tela.
""")

    st.image(
        "src/assets/tutoriais/CTPS_03.jpg",
        width=350
    )


    # ETAPA 4

    st.markdown("""
**4.** Tire um **print completo e legível** dessa tela para enviar no Lugarh.
""")


# CONFERÊNCIA DOS DADOS PREENCHIDOS

st.subheader("Confira também os dados preenchidos no Lugarh")

st.write(
    "Além de anexar o print da CTPS Digital, alguns dados precisam ser "
    "preenchidos no formulário. Antes de finalizar, confira as informações "
    "digitadas."
)

st.markdown("""
Confira:

- **Nº da CTPS**;
- **Série**;
- **Data de emissão**;
- **UF**.
""")


# ORIENTAÇÃO SOBRE NÚMERO E SÉRIE

st.info(
    "Na CTPS Digital, o **Nº da CTPS** corresponde aos **7 primeiros dígitos do CPF** "
    "e a **Série** corresponde aos **4 últimos dígitos do CPF**."
)


# AVISO FINAL

st.warning(
    "Revise os dados preenchidos no Lugarh e confira se estão corretos "
    "antes de finalizar o envio."
)
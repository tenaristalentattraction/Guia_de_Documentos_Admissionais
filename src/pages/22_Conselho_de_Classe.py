import streamlit as st

st.set_page_config(
    page_title="Conselho de Classe",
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
    '<div class="lugarh-title">Conselho de Classe</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lugarh-subtitle">'
    'Orientações para comprovação do registro profissional'
    '</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "Caso sua função exija registro em **Conselho de Classe**, apresente "
    "um documento oficial que comprove seu registro profissional."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Seu **nome** deve estar visível;
- O **Conselho de Classe** deve estar identificado;
- Seu **número de registro profissional** deve estar completo e legível;
- O documento deve estar **completo**, sem informações cortadas.
""")


# EXEMPLOS

st.markdown("#### Exemplos de Conselhos de Classe")

st.write(
    "O conselho responsável depende da sua formação e atividade profissional. "
    "Alguns exemplos são:"
)

st.markdown("""
- **CFT** – Conselho Federal dos Técnicos Industriais;
- **CREA** – Conselho Regional de Engenharia e Agronomia;
- **CRQ** – Conselho Regional de Química;
- Outros conselhos profissionais relacionados à sua formação ou atividade.
""")


# DOCUMENTOS ACEITOS

st.markdown("#### O que pode ser apresentado?")

st.markdown("""
Você pode apresentar, conforme disponibilidade do seu Conselho de Classe:

- **Carteira profissional física**;
- **Carteira profissional digital**;
- **Certidão ou comprovante oficial de registro**;
- Outro documento oficial emitido pelo conselho que permita identificar seu registro profissional.
""")


# COMO OBTER

st.markdown("#### Não possui o comprovante em mãos?")

with st.expander("📄 Orientações para localizar o documento online"):

    st.write(
        "Acesse o **site ou aplicativo oficial do seu Conselho de Classe** "
        "e procure pelos serviços disponíveis ao profissional."
    )

    st.markdown("""
Procure por opções como:

- **Carteira profissional digital**;
- **Certidão de registro**;
- **Comprovante de registro**;
- **Regularidade profissional**.
""")

    st.write(
        "Caso não encontre o documento online, entre em contato diretamente "
        "com o Conselho de Classe responsável pelo seu registro."
    )


# AVISO FINAL

st.warning(
    "O documento enviado deve corresponder ao Conselho de Classe relacionado "
    "à sua atividade profissional e permitir a identificação do seu registro."
)
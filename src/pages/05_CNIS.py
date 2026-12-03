import streamlit as st

st.set_page_config(
    page_title="CNIS",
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
    '<div class="lugarh-title">CNIS</div>',
    unsafe_allow_html=True
)


# CONFERÊNCIA

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- O documento deve estar **completo e legível**;
- Seu **nome** e os dados de identificação devem estar visíveis;
- Certifique-se de que nenhuma informação importante ficou cortada;
- Caso não existam registros vinculados ao seu CPF, envie o **print da mensagem apresentada pelo Meu INSS**.
""")


# COMO OBTER

st.markdown("#### Como obter o CNIS")

st.write(
    "O Extrato de Contribuição (CNIS) pode ser obtido pelo "
    "**site ou aplicativo Meu INSS**."
)

with st.expander("📱 Orientações para obter o CNIS"):

    # ETAPA 1

    st.markdown("""
**1.** Acesse o **Meu INSS** pelo site ou aplicativo e clique em 
**Entrar com gov.br**. Faça o login utilizando seu CPF e senha.
""")

    st.image(
        "src/assets/tutoriais/cnis-01.png",
        use_container_width=True
    )


    # ETAPA 2

    st.markdown("""
**2.** Na página inicial, localize e selecione 
**Extrato de Contribuições (CNIS)**.
""")

    st.image(
        "src/assets/tutoriais/cnis-02.png",
        use_container_width=True
    )


    # ETAPA 3

    st.markdown("""
**3.** Após abrir o extrato, role a página até o final e clique em 
**Baixar Documento**.
""")


    # ETAPA 4

    st.markdown("""
**4.** Em **Tipo de Extrato**, selecione **Vínculos e contribuições**. O documento será baixado automaticamente.
""")

    st.image(
        "src/assets/tutoriais/cnis-03.png",
        use_container_width=True
    )

    st.markdown("""
**5.** Salve como imagem ou tire print e envie no Lugarh.
""")

    st.image(
        "src/assets/tutoriais/cnis_com_vinculo.jpg",
        use_container_width=True
    )

# SEM REGISTROS

st.markdown("#### Não aparecem informações no seu CNIS?")

st.write(
    "Caso o Meu INSS informe que não existem registros vinculados ao seu CPF, "
    "envie no Lugarh um **print da mensagem apresentada**."
)

col1, col2, col3 = st.columns([0.5, 4, 0.5])

with col2:
    st.image(
        "src/assets/tutoriais/cnis_sem_vinculo.jpg",
        use_container_width=True
    )

# PIS / NIT

st.markdown("#### CNIS como comprovante do PIS")

st.write(
    "O Extrato CNIS também pode ser utilizado como comprovante do número "
    "do **PIS**. No documento, o número poderá aparecer identificado como **NIT**."
)
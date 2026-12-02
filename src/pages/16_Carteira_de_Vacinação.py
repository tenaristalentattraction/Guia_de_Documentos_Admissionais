import streamlit as st

st.set_page_config(
    page_title="Carteira de Vacinação",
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
    '<div class="lugarh-title">Carteira de Vacinação</div>',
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
    "Você pode apresentar sua **Carteira de Vacinação física** ou a "
    "**Carteira Nacional de Vacinação Digital** disponível no Meu SUS Digital."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Seu **nome** deve estar visível no documento;
- Os registros de vacinação devem estar **completos e legíveis**;
- Certifique-se de que nenhuma informação importante ficou cortada;
""")


# CARTEIRA FÍSICA

st.markdown("#### Carteira de Vacinação física")

st.write(
    "Se você possui a carteira física, será necessário enviar as imagens "
    "que permitam identificar o titular e visualizar os registros de vacinação."
)

st.markdown("""
Envie:

- Uma foto da **página em que aparece o nome do titular da carteira**;
- Fotos das **páginas que contêm os registros de vacinação**.
""")


# MEU SUS DIGITAL

st.markdown("#### Carteira de Vacinação Digital")

st.write(
    "Você também pode obter sua carteira pelo **Meu SUS Digital**, "
    "utilizando o site ou aplicativo."
)

with st.expander("📱 Orientações para baixar a Carteira de Vacinação Digital"):

    # ETAPA 1

    st.markdown("""
**1.** Acesse o **Meu SUS Digital** pelo site ou aplicativo e entre 
com sua conta **gov.br**.
""")

    # ETAPA 2

    st.markdown("""
**2.** Após o acesso, entre em **Minha Saúde** e selecione **Vacinas**.
""")

    st.image(
        "src/assets/tutoriais/cartao_sus_app_01.png",
        width=350
    )



    # ETAPA 3

    st.markdown("""
**3.** Acesse a opção de 
**Suas vacinas**.
""")

    st.image(
        "src/assets/tutoriais/vacinas_02.jpg",
        width=350
    )
    # ETAPA 4

    st.markdown("""
**4.** Abra o **Cartão Digital de Vacinas** e selecione **Exportar documento**.
""")

    st.image(
        "src/assets/tutoriais/vacinas_01.jpg",
        width=350
    )

    # ETAPA 5

    st.markdown("""
**5.** Salve o documento e envie a imagem no **Lugarh**.
""")


# CARTEIRA EXTRAVIADA

st.markdown(
    "#### Perdeu a carteira física e as vacinas não aparecem no Meu SUS Digital?"
)

st.write(
    "Caso sua **Carteira de Vacinação física tenha sido extraviada** e os "
    "registros também não estejam disponíveis no **Meu SUS Digital**, "
    "entre em contato com a **equipe de RH**."
)

st.info(
    "A equipe orientará sobre a relação de vacinas que deverá ser apresentada "
    "para o processo admissional."
)
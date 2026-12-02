import streamlit as st

st.set_page_config(
    page_title="Carteira de Vacinação COVID-19",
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
    '<div class="lugarh-title">Carteira de Vacinação COVID-19</div>',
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
    "Para comprovar a vacinação contra a **COVID-19**, você pode apresentar "
    "a carteira física de vacinação ou o **Certificado Nacional de Vacinação "
    "COVID-19** disponível no Meu SUS Digital."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Seu **nome** deve estar visível;
- Os registros de vacinação contra a **COVID-19** devem estar legíveis;
- Certifique-se de que nenhuma informação importante ficou cortada;
- Caso utilize a carteira física, inclua a **página de identificação** e as **páginas com os registros de vacinação contra a COVID-19**.
""")


# CARTEIRA FÍSICA

st.markdown("#### Carteira de Vacinação física")

st.write(
    "Caso utilize a carteira física, envie as imagens que permitam identificar "
    "o titular e visualizar os registros de vacinação contra a COVID-19."
)

st.markdown("""
Envie:

- Uma foto da **página em que aparece o nome do titular da carteira**;
- Fotos das **páginas que apresentam os registros das doses contra a COVID-19**.
""")


# MEU SUS DIGITAL

st.markdown("#### Certificado de Vacinação COVID-19")

st.write(
    "Você também pode obter o comprovante pelo **Meu SUS Digital**, "
    "utilizando o site ou aplicativo."
)

with st.expander("📱 Orientações para baixar o Certificado de Vacinação COVID-19"):

    # ETAPA 1

    st.markdown("""
**1.** Acesse o **Meu SUS Digital** pelo site ou aplicativo e entre 
com sua conta **gov.br**.
""")

    st.image(
        "src/assets/tutoriais/cartao_sus_app_01.png",
        width=350
    )

    # ETAPA 2

    st.markdown("""
**2.** Após o acesso, entre em **Minha Saúde** e selecione **Vacinas**.
""")


    st.image(
        "src/assets/tutoriais/vacinas_02.jpg",
        width=350
    )


    # ETAPA 3

    st.markdown("""
**3.** Na área de vacinação, acesse os documentos disponíveis e selecione 
**Certificado de Vacinação COVID-19**.
""")


    # ETAPA 4

    st.markdown("""
**4.** Abra o **Cartão Digital de Vacinas** e selecione **Exportar documento**.
""")

    st.image(
        "src/assets/tutoriais/vacina_covid.jpg",
        width=350
    )

    # ETAPA 5

    st.markdown("""
**5.** Salve o documento e envie a imagem no **Lugarh**.
""")

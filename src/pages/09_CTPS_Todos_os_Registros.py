import streamlit as st

st.set_page_config(
    page_title="CTPS - Todos os Registros",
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
    '<div class="lugarh-title">CTPS - Todos os Registros</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lugarh-subtitle">'
    'Orientações para o envio dos registros profissionais'
    '</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "Neste campo, apresente os todos os registros dos seus **vínculos profissionais** "
    "disponíveis na Carteira de Trabalho."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Os documentos e imagens devem estar **completos e legíveis**;
- Certifique-se de que nenhuma informação importante ficou cortada;
- Caso possua registros na **CTPS física**, inclua também as fotos das páginas correspondentes;
- Confira se não deixou de incluir vínculos que constam apenas na carteira física.
""")

# REGISTROS DIGITAIS

st.markdown("#### Registros da CTPS Digital")

st.write(
    "Na Carteira de Trabalho Digital, consulte seus contratos de trabalho "
    "para visualizar os vínculos registrados."
)

with st.expander("📱 Orientações para consultar os registros digitais"):

    # ETAPA 1

    st.markdown("""
**1.** Acesse a **Carteira de Trabalho Digital** utilizando sua conta **gov.br**.
""")

    # ETAPA 2

    st.markdown("""
**2.** No aplicativo, acesse a área de **Contratos** para visualizar 
seus vínculos profissionais.
""")

    st.image(
        "src/assets/tutoriais/CTPS_Registros.png",
        use_container_width=True
    )


    # ETAPA 4

    st.markdown("""
**4.** Envie no Lugarh os prints dos registros, garantindo que as informações 
estejam completas e legíveis.
""")


# REGISTROS DA CTPS FÍSICA

st.markdown("#### Possui registros na CTPS física?")

st.write(
    "Se você possui vínculos registrados na **Carteira de Trabalho física**, "
    "fotografe também as páginas que contenham esses registros e inclua as "
    "imagens junto aos registros digitais."
)

st.markdown("""
Ao fotografar a CTPS física:

- Fotografe a **página inteira**;
- Garanta que as informações do vínculo estejam legíveis;
- Evite reflexos, sombras ou partes cortadas;
- Inclua todas as páginas que contenham registros profissionais relevantes.
""")

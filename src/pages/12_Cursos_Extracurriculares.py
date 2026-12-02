import streamlit as st

st.set_page_config(
    page_title="3 Últimos Cursos Extracurriculares",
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
    '<div class="lugarh-title">3 Últimos Cursos Extracurriculares</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lugarh-subtitle">'
    'Orientações para o envio dos certificados'
    '</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "Envie os certificados dos **3 cursos extracurriculares mais recentes** "
    "que você realizou."
)

st.write(
    "Podem ser considerados, por exemplo, **cursos técnicos, cursos "
    "profissionalizantes, cursos de qualificação, idiomas, informática "
    "e outras capacitações complementares**."
)

# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Seu **nome** deve estar visível;
- O **nome do curso** deve estar identificado;
- A **instituição responsável** pelo curso deve aparecer no certificado;
- O certificado deve estar **completo e legível**.
""")


# FORMAÇÃO TÉCNICA

st.markdown("#### Possui formação técnica?")

st.write(
    "Caso possua **certificado de formação técnica**, inclua-o também "
    "neste campo."
)


# NÃO POSSUI CERTIFICADOS

st.markdown("#### Não possui certificados?")

st.write(
    "Caso não possua certificados de cursos extracurriculares, entre em "
    "contato com a **equipe de RH** para verificar a exigência para a sua vaga."
)
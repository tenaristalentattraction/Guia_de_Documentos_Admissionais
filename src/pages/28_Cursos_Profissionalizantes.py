import streamlit as st


st.set_page_config(
    page_title="Cursos Profissionalizantes",
    page_icon="🎓",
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
    '<div class="lugarh-title">Cursos Profissionalizantes</div>',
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
    "Apresente os certificados dos **cursos profissionalizantes** "
    "que você possui."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Seu **nome** deve estar visível;
- O **nome do curso** deve estar identificado;
- A **instituição responsável** deve aparecer no certificado;
- A **data de conclusão** deve estar legível;
- A **carga horária** deve estar visível, quando disponível;
- O certificado deve estar **completo e legível**, sem informações cortadas.
""")


# EXEMPLOS

st.markdown("#### Exemplos de cursos profissionalizantes")

st.write(
    "Podem ser apresentados, por exemplo:"
)

st.markdown("""
- **Cursos de qualificação profissional**;
- **Cursos técnicos ou operacionais**;
- Cursos de **mecânica, elétrica, manutenção ou produção**;
- Cursos de **soldagem ou inspeção**;
- Cursos de **segurança e qualidade**;
- Cursos **administrativos ou de informática**;
- Outras capacitações relacionadas à sua formação ou experiência profissional.
""")


# MAIS DE UM CERTIFICADO

st.markdown("#### Possui mais de um certificado?")

st.write(
    "Se você possui mais de um curso profissionalizante, envie os "
    "**certificados correspondentes** no campo solicitado."
)


# NÃO POSSUI

st.markdown("#### Não possui cursos profissionalizantes?")

st.error(
    "**Não faça o upload de outro documento apenas para concluir a pendência.** "
    "Aguarde a orientação da equipe de RH."
)
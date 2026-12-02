import streamlit as st

st.set_page_config(
    page_title="Diploma ou Comprovante de Matrícula",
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
    '<div class="lugarh-title">Diploma ou Comprovante de Matrícula</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lugarh-subtitle">'
    'Orientações para escolha e envio do documento'
    '</div>',
    unsafe_allow_html=True
)

# CONFERÊNCIA FINAL

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- O documento deve estar **completo e legível**;
- Seu **nome** deve estar visível;
- O documento deve identificar a **instituição de ensino**;
- Caso envie um Comprovante de Matrícula, confira se o documento está **atualizado**.
""")

# ESTÁGIO

st.markdown("#### Se você está ingressando como Estagiário(a)")

st.write(
    "Envie um **Comprovante de Matrícula atualizado** da instituição "
    "de Ensino Superior em que você está matriculado(a)."
)

# COMPROVANTE DE MATRÍCULA

st.markdown("##### Como obter o Comprovante de Matrícula?")

with st.expander("🎓 Orientações para obter o Comprovante"):

    st.write(
        "O documento pode ser obtido diretamente pela sua "
        "instituição de ensino."
    )

    st.markdown("""
1. Acesse o **Portal do Aluno** da sua faculdade ou universidade;
2. Procure pela área de **Documentos**, **Declarações** ou **Serviços Acadêmicos**;
3. Localize a opção **Comprovante de Matrícula**, **Declaração de Matrícula** ou equivalente;
4. Gere ou baixe o documento atualizado;
5. Caso a instituição não disponibilize o documento online, solicite-o à **Secretaria Acadêmica**.
""")

    st.info(
        "O nome da opção pode variar de acordo com a instituição de ensino."
    )


# TRAINEE

st.markdown("#### Se você está ingressando como Trainee")

st.write(
    "O documento dependerá da sua situação acadêmica:"
)

st.markdown("""
- **Graduação concluída:** envie o **Diploma**;
- **Cursando o último semestre da graduação:** envie um **Comprovante de Matrícula atualizado**.
""")




# DIPLOMA AINDA NÃO EMITIDO

st.markdown("##### Concluiu a graduação, mas ainda não recebeu o Diploma?")

with st.expander("📜 Ver qual documento apresentar"):

    st.write(
        "Se você já concluiu a graduação, mas o Diploma ainda está em processo "
        "de emissão, poderá apresentar uma **Declaração ou Certificado de "
        "Conclusão de Curso** emitido pela instituição de ensino."
    )



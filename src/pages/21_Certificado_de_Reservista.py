import streamlit as st

st.set_page_config(
    page_title="Certificado de Reservista",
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
    '<div class="lugarh-title">Certificado de Reservista</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lugarh-subtitle">'
    'Orientações para obtenção e envio do documento militar'
    '</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "Apresente uma foto ou digitalização **completa e legível** "
    "do documento militar correspondente à sua situação."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Seu **nome** deve estar visível;
- O **R.A.** deve estar completo e legível;
- Confira se a **data de expedição** está visível;
- O tipo de documento militar deve estar identificado.
""")


# DOCUMENTOS ACEITOS

st.markdown("#### Qual documento devo apresentar?")

st.write(
    "O documento pode variar de acordo com a sua situação militar."
)

st.markdown("""
Podem ser apresentados, por exemplo:

- **Certificado de Reservista (CR)**;
- **Certificado de Dispensa de Incorporação (CDI)**;
- Outro documento militar oficial correspondente à sua situação.
""")


# SEGUNDA VIA

st.markdown("#### Não possui mais o documento?")

st.write(
    "Caso tenha perdido o documento, consulte o portal oficial do "
    "**Alistamento Militar Online** para verificar as opções disponíveis."
)

with st.expander("📄 Orientações para consultar ou solicitar o documento"):

    st.markdown("""
**1.** Acesse o portal **Alistamento Militar Online**.
""")

    st.link_button(
        "🌐 Acessar Alistamento Militar Online",
        "https://alistamento.eb.mil.br/lista-servicos"
    )

    st.markdown("""
**2.** Selecione a opção
**Certificados Militares — CDI / Reservista / 2ª via**.
""")

    st.image(
        "src/assets/tutoriais/reservista.png",
        caption="Clique em Certificados Militares — CDI / Reservista / 2ª via.",
        use_container_width=True
    )

    st.markdown("""
**3.** Siga as orientações apresentadas pelo portal para consultar ou 
solicitar o documento correspondente.
""")

    st.info(
        "Caso não consiga realizar a solicitação online, consulte no próprio "
        "portal a opção **Locais de Atendimento** para localizar uma "
        "Junta de Serviço Militar."
    )

    # CONFERÊNCIA DOS DADOS PREENCHIDOS

st.subheader("Confira também os dados preenchidos no Lugarh")

st.write(
    "Além de anexar o documento militar, algumas informações precisam ser "
    "preenchidas no formulário. Antes de finalizar, compare os dados "
    "digitados com os que aparecem no documento anexado."
)

st.markdown("""
Confira:

- **R.A.**;
- **Data de Expedição**;
- **UF**;
- **Tipo Documento Militar**.
""")

st.warning(
    "Os dados preenchidos no Lugarh devem corresponder às informações "
    "do documento militar anexado. Revise tudo antes de finalizar o envio."
)
import streamlit as st

st.set_page_config(
    page_title="Título Eleitoral",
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
    '<div class="lugarh-title">Título Eleitoral</div>',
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
    "Você pode apresentar uma foto do **Título Eleitoral físico** ou "
    "um print da versão digital disponível no aplicativo **e-Título**."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Seu **nome** deve estar visível;
- O **número do Título Eleitoral** deve estar completo e legível;
- Confira se **zona e seção eleitoral** estão visíveis;
- Nenhuma informação importante deve estar cortada;
- Caso utilize o título físico, tire uma foto nítida e sem reflexos.
""")


# TÍTULO FÍSICO

st.markdown("#### Título Eleitoral físico")

st.write(
    "Caso possua o documento físico, você pode enviar uma foto completa "
    "e legível do Título Eleitoral."
)

st.image(
    "src/assets/tutoriais/título_eleitor_01.png",
    use_container_width=True
)


# E-TÍTULO

st.markdown("#### Título Eleitoral Digital")

st.write(
    "Você também pode apresentar a versão digital disponível no aplicativo "
    "**e-Título**."
)

with st.expander("📱 Orientações para acessar o e-Título"):

    st.markdown("##### Primeiro acesso ao aplicativo")

    st.markdown("""
**1.** Baixe gratuitamente o aplicativo **e-Título** pela loja de aplicativos do seu celular.

**2.** Preencha os dados solicitados, como **nome completo, data de nascimento, CPF ou número do Título de Eleitor e nome dos pais**.

**3.** Responda às **perguntas de segurança** apresentadas para confirmar sua identidade.

**4.** Crie uma **senha de acesso** para concluir a configuração.
""")

    st.info(
        "Preencha os dados exatamente como constam no seu cadastro eleitoral. "
        "Diferenças nos dados informados podem impedir a validação do acesso."
    )

    st.markdown("##### Após acessar")

    st.write(
        "Abra seu **Título Eleitoral Digital** e tire um print completo "
        "e legível da tela para enviar no Lugarh."
    )
    col1, col2, col3 = st.columns([1.5, 1, 1.5])

    with col2:
        st.image(
            "src/assets/tutoriais/título_eleitor_02.png",
            use_container_width=True
        )


    # CONFERÊNCIA DOS DADOS PREENCHIDOS

st.subheader("Confira também os dados preenchidos no Lugarh")

st.write(
    "Além de anexar a imagem do Título Eleitoral, alguns dados do documento "
    "precisam ser preenchidos. Antes de finalizar, compare as informações "
    "digitadas com as que aparecem no seu Título Eleitoral."
)

st.markdown("""
Confira:

- **Nº de Inscrição**;
- **Zona**;
- **Seção**;
- **Cidade**;
- **Data de Emissão**.
""")

st.warning(
    "Os dados preenchidos no Lugarh devem corresponder às informações "
    "do Título Eleitoral anexado. Revise tudo antes de finalizar o envio."
)
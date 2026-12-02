import streamlit as st

st.set_page_config(
    page_title="Certidão de Casamento",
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
    '<div class="lugarh-title">Certidão de Casamento</div>',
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
    "Apresente o documento correspondente à sua situação: "
    "**Certidão de Casamento** ou documento que comprove a **União Estável**."
)

# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- A certidão deve aparecer **completa**, sem informações ou partes cortadas;
- Todos os dados devem estar **legíveis**;
- Se o documento possuir mais de uma página, envie todas as páginas necessárias;
- Certifique-se de que eventuais **averbações** também estejam visíveis;
- Evite imagens com reflexos, sombras ou baixa resolução.
""")


# SEGUNDA VIA

st.markdown("#### Não possui mais a sua Certidão de Casamento?")

st.write(
    "Caso não tenha mais o documento, você pode solicitar uma "
    "**segunda via online ou diretamente no Cartório de Registro Civil**."
)

with st.expander("📄 Orientações para solicitar a segunda via"):

    st.markdown("#### Solicitação online")

    st.markdown("""
    A segunda via da Certidão de Nascimento pode ser solicitada online
    pelo portal **Registro Civil**.

    Siga as etapas abaixo:
    """)


# ============================================================
# ETAPA 1 — ACESSAR O SERVIÇO
# Imagem: página inicial do portal, com o botão
# "Pedir 2ª via da certidão".
# ============================================================

    st.markdown("##### 1. Acesse o serviço de segunda via")

    st.markdown("""
    No portal Registro Civil, clique em **“Pedir 2ª via da certidão”**.
    """)

    st.image(
        "src/assets/tutoriais/certidao_nascimento_01.png",
        caption="Clique em “Pedir 2ª via da certidão”.",
        use_container_width=True
    )


# ============================================================
# ETAPA 2 — FAZER LOGIN
# Imagem: tela com as opções de autenticação
# IdRC, ICP-Brasil e Gov.br.
# ============================================================

    st.markdown("##### 2. Faça sua autenticação")

    st.markdown("""
    Escolha uma das opções disponíveis para entrar no portal e faça sua autenticação.
    """)

    st.image(
        "src/assets/tutoriais/certidao_nascimento_02.png",
        caption="Escolha uma das formas disponíveis para acessar o serviço.",
        use_container_width=True
    )


    st.markdown("##### 3. Preencha os dados da solicitação")

    st.markdown("""
    Preencha as **3 etapas indicadas pelo próprio portal**:

    1. **Tipo de certidão e cartório:** selecione **Casamento** e informe onde o registro foi realizado;
    2. **Dados da certidão:** preencha as informações solicitadas para localizar o registro;
    3. **Formato da certidão:** escolha a opção desejada para emissão da segunda via.

    Depois, confira as informações e **conclua a solicitação seguindo as orientações apresentadas pelo portal**.
    """)

    st.image(
        "src/assets/tutoriais/certidao_nascimento_03.png",
        caption="Preencha as etapas indicadas pelo portal para solicitar a segunda via.",
        use_container_width=True
    )


    st.markdown("##### Solicitação no cartório")

    st.write(
        "Você também pode solicitar a segunda via diretamente em um "
        "Cartório de Registro Civil. Se possível, tenha em mãos informações "
        "que auxiliem na localização do registro do casamento."
    )
import streamlit as st

st.set_page_config(
    page_title="Cartão SUS",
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
    '<div class="lugarh-title">Cartão SUS</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lugarh-subtitle">'
    'Orientações para obtenção e envio do documento'
    '</div>',
    unsafe_allow_html=True
)

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- A imagem deve mostrar o cartão **completo**, sem partes cortadas;
- Seu **nome** deve estar legível;
- O **Número do CNS** deve aparecer completo e legível;
- Evite fotos com reflexos, sombras ou baixa resolução.
""")


# CARTÃO FÍSICO

st.markdown("#### Cartão SUS físico")

st.write(
    "Se você possui o cartão físico, fotografe o documento de forma que "
    "as informações estejam completas e legíveis."
)

st.image(
    "src/assets/tutoriais/exemplo_cartao_sus_frente_verso.png",
    width=700
)

st.info(
    "O número do CNS está localizado no verso do cartão, identificado "
    "como **Nº do Cartão**."
)


# VERSÃO DIGITAL

st.markdown("#### Não possui o cartão físico?")

st.write(
    "Você também pode consultar seu Cartão Nacional de Saúde pelo "
    "site ou aplicativo **Meu SUS Digital**."
)

with st.expander("📱 Ver como consultar pelo Meu SUS Digital"):

    st.write(
        "O caminho é o mesmo pelo site ou pelo aplicativo:"
    )

    st.markdown("""
1. Acesse o **Meu SUS Digital** pelo site ou aplicativo.
2. Entre com sua conta **gov.br**. """)
    
    st.image(
        "src/assets/tutoriais/cartao_sus_app_01.png",
        caption="Acesse o Meu SUS Digital",
        width=350
    )
    st.markdown("""
3. Acesse **Perfil**.
4. Selecione **Cartão Nacional de Saúde**.
""")
    st.image(
    "src/assets/tutoriais/cartao_sus_app_02.png",
    caption="Clique em Cartão Nacional de Saúde",
    width=350
    )
    st.markdown("""
5. Localize seu **nome completo** e o **número do CNS**.
6. Tire um print da tela para enviar no Lugarh.
""")


    st.warning(
        "O print deve mostrar claramente seu nome e o número do CNS."
    )


# CONFERÊNCIA DO FORMULÁRIO

st.subheader("Confira também os dados preenchidos no Lugarh")

st.write(
    "Além de anexar a imagem do documento, você deverá informar o "
    "**Número do CNS** no formulário."
)

st.warning(
    "Confira se o Número do CNS digitado no Lugarh é o mesmo apresentado "
    "no documento anexado."
)
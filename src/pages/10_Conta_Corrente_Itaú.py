import streamlit as st

st.set_page_config(
    page_title="Conta Corrente Itaú",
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
    '<div class="lugarh-title">Conta Corrente Itaú</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lugarh-subtitle">'
    'Orientações para o envio dos dados bancários'
    '</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "Apresente um comprovante da sua conta no **Itaú** que permita "
    "identificar claramente o titular e os dados bancários."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Seu **nome** deve estar visível;
- O número da **agência** deve aparecer completo;
- O número da **conta** deve estar completo e legível;
- A conta apresentada deve ser de **sua titularidade**.
""")


# COMPROVANTES ACEITOS

st.markdown("#### Quais comprovantes podem ser enviados?")

st.write(
    "Você pode utilizar uma das opções abaixo:"
)


# CARTÃO

st.markdown("##### Cartão da conta")

st.write(
    "Caso seu cartão apresente os dados bancários necessários, "
    "você pode enviar uma foto legível."
)

st.image(
    "src/assets/tutoriais/itau_01.png",
       width=350
    )
st.warning(
    "Antes de enviar a foto do cartão, oculte o **número do cartão**, "
    "a **validade** e o **CVV**. Deixe visíveis apenas as informações "
    "necessárias para a conferência, como **nome do titular, agência e conta**."
)


# APLICATIVO

st.markdown("##### Aplicativo Itaú")

st.write(
    "Você também pode enviar um print do aplicativo que mostre seu "
    "**nome, agência e conta**."
)

st.image(
    "src/assets/tutoriais/itau_02.png",
       width=350
    )

# O QUE NÃO ENVIAR

st.markdown("#### O que não deve ser enviado?")

st.error(
    "Não envie dados bancários escritos à mão, conta de terceiros "
    "ou conta-salário vinculada a outra empresa."
)


# NÃO POSSUI CONTA ITAÚ

# NÃO POSSUI CONTA ITAÚ

st.markdown("#### Não possui conta no Itaú?")

st.write(
    "Caso ainda não possua uma conta no Itaú, existem duas opções "
    "para providenciar a abertura."
)

with st.expander("🏦 Orientações para quem ainda não possui conta"):

    st.markdown("##### Conta corrente particular")

    st.write(
        "Você pode abrir uma **conta corrente particular diretamente pelo "
        "aplicativo Itaú**, seguindo as etapas apresentadas pelo próprio banco. "
        "Para essa opção, **não é necessária carta do RH**."
    )

    st.markdown("##### Conta-salário")

    st.write(
        "Caso opte pela abertura de uma **conta-salário**, entre em contato "
        "com a **equipe de RH** para solicitar a carta necessária para "
        "apresentação ao banco."
    )
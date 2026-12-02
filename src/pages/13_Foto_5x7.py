import streamlit as st

st.set_page_config(
    page_title="Foto 5x7",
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
    '<div class="lugarh-title">Foto 5x7</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lugarh-subtitle">'
    'Orientações para o envio da foto'
    '</div>',
    unsafe_allow_html=True
)


# INTRODUÇÃO

st.write(
    "A foto será utilizada para a **confecção do crachá** e outras "
    "mídias internas. Você pode tirar a foto com o próprio celular, "
    "seguindo as orientações abaixo."
)


# CHECKLIST

st.markdown("### O que conferir antes do envio:")

st.markdown("""
- Utilize um **fundo branco e sem objetos**;
- Tire a foto em um ambiente com **boa iluminação**;
- Mantenha o **rosto centralizado e voltado para a câmera**;
- Evite sombras sobre o rosto ou no fundo;
- Utilize uma **camiseta, camisa ou blusa com os ombros cobertos**, evitando regatas;
- Não utilize **filtros ou efeitos**;
- Confira se a foto está **nítida e com boa resolução**.
""")


# EXEMPLO

st.markdown("#### Exemplo de enquadramento")

st.write(
    "Utilize o exemplo abaixo como referência para posicionamento "
    "e enquadramento:"
)

col1, col2, col3 = st.columns([1.5, 1, 1.5])

with col2:
    st.image(
        "src/assets/tutoriais/foto_5x7.png",
        caption="Exemplo de enquadramento para a foto 5x7",
        use_container_width=True
    )
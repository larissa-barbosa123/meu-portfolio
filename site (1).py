
import streamlit as st

st.set_page_config(page_title="Meu Portfólio", page_icon="🌷")

st.title("🌷 Meu Portfólio 🌷")

st.write("Olá! Seja bem-vindo(a) ao meu portfólio!")

st.write("Aqui você vai conhecer um pouco sobre mim, meus estudos e meus interesses.")


st.header("Sobre mim")

st.write("""
Meu nome é Larissa e sou estudante do curso Técnico em Informática.
Uma pessoa que gosta de aproveitar a vida, comer, dormir, viajar e 
experimentar coisas novas. Gosta de conhecer lugares e viver experiências
 diferentes. Recentemente aprendeu a andar de moto e descobriu que gosta 
 bastante dessa atividade.
""")


st.image("tecnologia.svg", width=400)

# Formação
st.header("Minha formação")

st.write("Curso: Técnico em Informática")
st.write("Instituição: Instituto Federal de Mato Grosso do Sul - Campus Ponta Porã")
st.write("Ano: 3º ano do Ensino Médio - 6 semestres")

st.subheader("Disciplinas de que mais gosto")

st.write("- Segurança da Informação")
st.write("- Português e Literatura")
st.write("- História")


st.header("Minhas habilidades")

st.write("- Comunicação.")
st.write("- Facilidade de adaptação.")
st.write("- Facilidade para conhecer pessoas e conversar.")
st.write("- Criatividade e espontaneidade.")

# Hobbies
st.subheader("Meus hobbies")

st.write("- Ouvir música")
st.write("- Assistir séries.")
st.write("- Andar de moto")

# Área de interesse
st.subheader("Área da informática em que gostaria de trabalhar")

st.write("""
Atualmente, não me identifico muito com a área de Informática. 
Tenho interesse em seguir outros caminhos, principalmente 
Administração e Direito. Ainda estou construindo meus planos 
para o futuro e conhecendo melhor as possibilidades..
""")

# Formulário do visitante
st.header("Conheça o visitante")

nome = st.text_input("Digite seu nome")

idade = st.number_input("Digite sua idade", min_value=0, max_value=120)

curso = st.selectbox(
    "Qual curso você tem interesse?",
    [
        "Informática",
        "Desenvolvimento de Sistemas",
        "Redes de Computadores",
        "Segurança da Informação"
    ]
)

mensagem = st.text_area("Deixe uma mensagem")

# Botão para mostrar as informações
if st.button("Exibir informações"):

    st.subheader("Informações do visitante")

    st.write("Nome:", nome)
    st.write("Idade:", idade)
    st.write("Curso escolhido:", curso)
    st.write("Mensagem:", mensagem)

    # Verifica a idade do visitante
    if idade >= 18:
        st.write("O visitante é maior de idade.")
    else:
        st.write("O visitante é menor de idade.")

# Calculadora
st.header("Calculadora")

numero1 = st.number_input("Digite o primeiro número")

numero2 = st.number_input("Digite o segundo número")

operacao = st.selectbox(
    "Escolha uma operação",
    ["Adição", "Subtração", "Multiplicação", "Divisão"]
)

# Realiza o cálculo escolhido
if st.button("Calcular"):

    if operacao == "Adição":
        resultado = numero1 + numero2
        st.write("Resultado:", resultado)

    elif operacao == "Subtração":
        resultado = numero1 - numero2
        st.write("Resultado:", resultado)

    elif operacao == "Multiplicação":
        resultado = numero1 * numero2
        st.write("Resultado:", resultado)

    elif operacao == "Divisão":

        # Verifica se o segundo número é zero
        if numero2 == 0:
            st.error("Não é possível dividir por zero.")
        else:
            resultado = numero1 / numero2
            st.write("Resultado:", resultado)

# Final da página
st.write("---")
st.write("Obrigada por visitar meu portfólio!")

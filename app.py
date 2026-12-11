
import streamlit as st

st.set_page_config(page_title="Meu Portfólio", page_icon="🌷")

st.title("🌷 Meu Portfólio")
st.subheader("Bem-vindo(a) ao meu cantinho!")

st.write("Aqui você vai conhecer um pouco sobre mim, meus gostos e meus planos.")

st.header("Sobre mim")

st.write("""
Meu nome é Larissa e sou estudante do 3º ano do curso Técnico em Informática.

Sou uma pessoa que gosta de aproveitar a vida e experimentar coisas novas.

Gosto de comer, dormir, viajar e conhecer lugares diferentes.

Recentemente aprendi a andar de moto e gostei bastante dessa experiência.

Também gosto de ouvir música e assistir séries nas horas vagas.

Ainda estou descobrindo o que quero fazer no futuro e quais caminhos quero seguir.
""")

coluna1, coluna2 = st.columns(2)

with coluna1:
    st.image("kuromi.jpg", width=300)

with coluna2:
    st.image("hello.jpg", width=300)

st.header("🎓 Minha formação")

st.write("Curso: Técnico em Informática")
st.write("Instituição: Instituto Federal de Mato Grosso do Sul - Campus Ponta Porã")
st.write("Ano: 3º ano do Ensino Médio - 6 semestre")

st.subheader("Disciplinas de que mais gosto")

st.write("- História")
st.write("- Português e Literatura")
st.write("- Segurança da Informação")

st.header("✨ Minhas habilidades")

st.write("- Boa comunicação")
st.write("- Facilidade de adaptação")
st.write("- Facilidade para conversar com as pessoas")
st.write("- Espontaneidade")
st.write("- Facilidade para experimentar coisas novas")

st.header("💗 Meus hobbies")

st.write("- Ouvir música")
st.write("- Assistir séries")
st.write("- Viajar")
st.write("- Experimentar coisas novas")
st.write("- Andar de moto")

st.header("📺 Minhas séries favoritas")

st.write("Aqui estão algumas das séries de que gosto:")

st.write("- Outer Banks")
st.write("- Stranger Things")
st.write("- The Umbrella Academy")

st.header("🎵 Músicas que gosto")

st.write("Algumas músicas que gosto de ouvir:")

st.write("- Sujeito de Sorte -  Belchior ")
st.write("- Me adora - Pitty")
st.write("- Sinais de Fogo - Preta Gil")

st.header("🌎 Meus planos para o futuro")

st.write("""
Não me identifico muito com a área de Informática,
mesmo fazendo o curso técnico.

Tenho interesse em seguir outros caminhos e penso em
cursar Administração ou Direito.

Ainda estou descobrindo o que realmente quero fazer,
mas pretendo conhecer novas possibilidades e aproveitar
as oportunidades que aparecerem.
""")

st.header("💌 Conheça o visitante")

nome = st.text_input("Qual é o seu nome?")

idade = st.number_input(
    "Qual é a sua idade?",
    min_value=0,
    max_value=120
)

curso = st.selectbox(
    "Qual curso você tem interesse?",
    [
        "Informática",
        "Administração",
        "Direito",
        "Outro"
    ]
)

mensagem = st.text_area("Deixe uma mensagem:")

if st.button("Exibir informações"):

    st.subheader("Informações do visitante")

    st.write("Nome:", nome)
    st.write("Idade:", idade)
    st.write("Curso escolhido:", curso)
    st.write("Mensagem:", mensagem)

    if idade >= 18:
        st.write("Você é maior de idade.")
    else:
        st.write("Você é menor de idade.")

st.header("🧮 Calculadora")

numero1 = st.number_input("Digite o primeiro número")

numero2 = st.number_input("Digite o segundo número")

operacao = st.selectbox(
    "Escolha uma operação:",
    ["Adição", "Subtração", "Multiplicação", "Divisão"]
)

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

        if numero2 == 0:
            st.error("Não é possível dividir por zero.")
        else:
            resultado = numero1 / numero2
            st.write("Resultado:", resultado)

# Final da página
st.write("---")
st.write("Obrigada por conhecer um pouquinho sobre mim! 💗")

import random
import sys
from collections import namedtuple

import discord
from discord.ext import commands

TOKEN = "SEU_TOKEN_AQUI"
LETRAS = "abcd"
NOTA_MINIMA = 0.7
TEMPO_LIMITE = 60

Pergunta = namedtuple("Pergunta", "categoria texto opcoes")

# A primeira alternativa é a correta; o programa embaralha na hora de mostrar.
PERGUNTAS = [
    Pergunta("Efeito estufa", "Qual gás mais contribui para o aquecimento "
             "global causado pelo ser humano?",
             ["Dióxido de carbono (CO2)", "Oxigênio (O2)",
              "Nitrogênio (N2)", "Hélio"]),
    Pergunta("Efeito estufa", "O que é o efeito estufa?",
             ["A retenção de calor na atmosfera por certos gases",
              "O aquecimento causado só pelo Sol",
              "O buraco na camada de ozônio",
              "A chuva ácida nas cidades"]),
    Pergunta("Efeito estufa", "Qual gás de efeito estufa é liberado pela "
             "pecuária e pelo cultivo de arroz?",
             ["Metano (CH4)", "Argônio", "Neônio", "Hélio"]),
    Pergunta("Efeito estufa", "Por que o desmatamento agrava o "
             "aquecimento global?",
             ["Libera carbono e reduz a absorção de CO2 pelas plantas",
              "Aumenta o oxigênio e esfria o planeta",
              "Não tem relação com o clima",
              "Só afeta os animais, não a atmosfera"]),
    Pergunta("Pegada de carbono", "O que a pegada de carbono mede?",
             ["As emissões de gases de efeito estufa de uma pessoa "
              "ou atividade",
              "O peso do lixo produzido por dia",
              "A área ocupada por uma casa",
              "Só o consumo de água"]),
    Pergunta("Pegada de carbono", "Em geral, qual alimento emite mais gases "
             "de efeito estufa por quilo produzido?",
             ["Carne bovina", "Arroz", "Feijão", "Batata"]),
    Pergunta("Pegada de carbono", "Na calculadora do projeto, em que unidade "
             "sai o resultado final?",
             ["Toneladas de CO2 por ano", "Litros de água por dia",
              "Graus Celsius", "Quilowatts por mês"]),
    Pergunta("Energia", "Qual fonte emite menos CO2 ao gerar eletricidade?",
             ["Solar", "Carvão mineral", "Óleo diesel", "Gasolina"]),
    Pergunta("Energia", "Quais destes são combustíveis fósseis?",
             ["Carvão, petróleo e gás natural",
              "Solar, eólica e hidrelétrica",
              "Etanol e biomassa",
              "Hidrogênio verde"]),
    Pergunta("Energia", "O que é energia renovável?",
             ["A que vem de fontes que se renovam, como sol e vento",
              "A que vem de fontes que acabam rápido",
              "A que só vem de usinas nucleares",
              "A que só vem do petróleo"]),
    Pergunta("Brasil e acordos", "Em que cidade brasileira foi realizada "
             "a COP30, em 2025?",
             ["Belém", "Rio de Janeiro", "Brasília", "Manaus"]),
    Pergunta("Brasil e acordos", "Qual acordo de 2015 busca limitar o "
             "aquecimento global bem abaixo de 2 °C?",
             ["Acordo de Paris", "Protocolo de Montreal",
              "Tratado de Tordesilhas", "Acordo de Bretton Woods"]),
    Pergunta("Brasil e acordos", "Qual bioma brasileiro armazena muito "
             "carbono e influencia as chuvas do país?",
             ["Amazônia", "Nenhum, biomas não influenciam o clima",
              "Só os desertos", "Só as áreas urbanas"]),
    Pergunta("Ações do dia a dia", "Qual transporte emite menos CO2 por "
             "passageiro?",
             ["Bicicleta ou caminhada", "Carro com uma só pessoa",
              "Avião em voos curtos", "Moto em viagens longas"]),
    Pergunta("Ações do dia a dia", "Qual atitude ajuda a reduzir emissões "
             "em casa?",
             ["Usar lâmpadas LED e economizar energia",
              "Deixar os aparelhos ligados o dia todo",
              "Usar o carro em trajetos curtos",
              "Queimar lixo no quintal"]),
]


def embaralhar(opcoes):
    embaralhadas = random.sample(opcoes, len(opcoes))
    return embaralhadas, embaralhadas.index(opcoes[0])


def texto_da_pergunta(numero, total, pergunta, opcoes):
    linhas = [f"Pergunta {numero}/{total} [{pergunta.categoria}]",
              pergunta.texto]
    linhas += [f"{letra}) {opcao}"
               for letra, opcao in zip(LETRAS, opcoes)]
    return "\n".join(linhas)


def montar_resultado(resultados):
    """resultados é uma lista de (categoria, acertou)."""
    linhas = [f"Você acertou {sum(a for _, a in resultados)} "
              f"de {len(resultados)}."]
    revisar = []
    for categoria in dict.fromkeys(c for c, _ in resultados):
        notas = [a for c, a in resultados if c == categoria]
        linhas.append(f"- {categoria}: {sum(notas)}/{len(notas)}")
        if sum(notas) / len(notas) < NOTA_MINIMA:
            revisar.append(categoria)
    if revisar:
        linhas.append("Vale revisar: " + ", ".join(revisar))
    return "\n".join(linhas)


def jogar_no_terminal():
    perguntas = random.sample(PERGUNTAS, len(PERGUNTAS))
    resultados = []
    try:
        for numero, pergunta in enumerate(perguntas, start=1):
            opcoes, certa = embaralhar(pergunta.opcoes)
            print("\n" + texto_da_pergunta(numero, len(perguntas),
                                           pergunta, opcoes))
            resposta = ""
            while len(resposta) != 1 or resposta not in LETRAS:
                resposta = input("Sua resposta (a-d): ").strip().lower()
            acertou = LETRAS.index(resposta) == certa
            print("Correto!" if acertou else
                  f"Errou. Resposta certa: {LETRAS[certa]}) {opcoes[certa]}")
            resultados.append((pergunta.categoria, acertou))
    except (KeyboardInterrupt, EOFError):
        print("\nQuiz encerrado.")
        return
    print("\n" + "=" * 40 + "\n" + montar_resultado(resultados))


class PerguntaView(discord.ui.View):
    """Botões A, B, C, D; só quem começou o quiz pode responder."""

    def __init__(self, autor):
        super().__init__(timeout=TEMPO_LIMITE)
        self.autor, self.escolha = autor, None
        for posicao, letra in enumerate(LETRAS):
            botao = discord.ui.Button(label=letra.upper(),
                                      style=discord.ButtonStyle.primary)
            botao.callback = self.responder(posicao)
            self.add_item(botao)

    def responder(self, posicao):
        async def callback(interacao):
            if interacao.user.id != self.autor.id:
                await interacao.response.send_message(
                    "Esse quiz é de outra pessoa. Use .quiz!", ephemeral=True)
                return
            self.escolha = posicao
            await interacao.response.edit_message(view=None)
            self.stop()
        return callback


intencoes = discord.Intents.default()
intencoes.message_content = True
bot = commands.Bot(command_prefix=".", intents=intencoes)


@bot.event
async def on_ready():
    print(f"Logado como {bot.user}")


sessoes = {}  # andamento do quiz de cada pessoa, para parar e retomar


async def fazer_quiz(ctx, sessao):
    perguntas = sessao["perguntas"]
    sessao["pausado"] = False
    while sessao["proximo"] <= len(perguntas) and not sessao["parando"]:
        numero = sessao["proximo"]
        pergunta = perguntas[numero - 1]
        opcoes, certa = embaralhar(pergunta.opcoes)
        view = PerguntaView(ctx.author)
        sessao["view"] = view
        sessao["mensagem"] = await ctx.send(
            texto_da_pergunta(numero, len(perguntas), pergunta, opcoes),
            view=view)
        await view.wait()
        if sessao["parando"]:
            await sessao["mensagem"].edit(view=None)
            break
        if view.escolha is None:
            await ctx.send("Tempo esgotado, quiz encerrado.")
            sessoes.pop(ctx.author.id, None)
            return
        acertou = view.escolha == certa
        sessao["resultados"].append((pergunta.categoria, acertou))
        await ctx.send("Correto!" if acertou else
                       f"Errou. Resposta certa: {LETRAS[certa].upper()}")
        sessao["proximo"] += 1

    if sessao["parando"]:
        sessao["parando"], sessao["pausado"] = False, True
        await ctx.send("Quiz pausado. Use .retomar para continuar.")
        return
    await ctx.send(montar_resultado(sessao["resultados"]))
    sessoes.pop(ctx.author.id, None)


@bot.command(name="quiz")
async def quiz(ctx, quantidade: int = 5):
    atual = sessoes.get(ctx.author.id)
    if atual and not atual["pausado"]:
        await ctx.send("Você já tem um quiz em andamento. Use .parar.")
        return
    sessao = {
        "perguntas": random.sample(
            PERGUNTAS, max(1, min(quantidade, len(PERGUNTAS)))),
        "proximo": 1, "resultados": [], "pausado": False, "parando": False,
        "view": None, "mensagem": None,
    }
    sessoes[ctx.author.id] = sessao
    await fazer_quiz(ctx, sessao)


@bot.command(name="parar")
async def parar(ctx):
    sessao = sessoes.get(ctx.author.id)
    if not sessao or sessao["pausado"] or sessao["parando"]:
        await ctx.send("Você não tem um quiz em andamento.")
        return
    sessao["parando"] = True
    sessao["view"].stop()


@bot.command(name="retomar")
async def retomar(ctx):
    sessao = sessoes.get(ctx.author.id)
    if not sessao or not sessao["pausado"]:
        await ctx.send("Você não tem um quiz pausado. Use .quiz.")
        return
    await ctx.send("Retomando de onde parou!")
    await fazer_quiz(ctx, sessao)


@quiz.error
async def quiz_erro(ctx, erro):
    if isinstance(erro, commands.BadArgument):
        await ctx.send("Use assim: .quiz ou .quiz 5")
    else:
        raise erro


if __name__ == "__main__":
    modo = (sys.argv[1] if len(sys.argv) > 1
            else input("Modo (terminal/discord): ")).strip().lower()
    if modo in ("discord", "dc"):
        if TOKEN == "SEU_TOKEN_AQUI":
            sys.exit("Coloque o seu token na constante TOKEN.")
        bot.run(TOKEN)
    else:
        jogar_no_terminal()

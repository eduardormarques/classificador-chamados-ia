"""Classificador simples de chamados de suporte.

Projeto de estudo de IA/ML: prevê a categoria de um chamado a partir
da descrição, usando palavras-chave ponderadas por categoria.
"""
import unicodedata

PALAVRAS = {
    "Rede": ["rede", "internet", "vpn", "wifi", "conexao", "sem acesso"],
    "Acesso": ["senha", "login", "usuario", "permissao", "bloqueado", "acesso negado"],
    "Hardware": ["impressora", "monitor", "teclado", "mouse", "computador", "nao liga"],
    "Software": ["sistema", "programa", "erro", "travando", "lento", "atualizacao"],
}


def normalizar(texto):
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c))


def classificar(descricao):
    texto = normalizar(descricao)
    pontuacoes = {}
    for categoria, palavras in PALAVRAS.items():
        pontuacoes[categoria] = sum(1 for p in palavras if normalizar(p) in texto)

    melhor = max(pontuacoes, key=pontuacoes.get)
    total = sum(pontuacoes.values())
    confianca = (pontuacoes[melhor] / total * 100) if total else 0
    return melhor, confianca, pontuacoes


if __name__ == "__main__":
    exemplos = [
        "Estou sem acesso à rede e a VPN não conecta",
        "Esqueci minha senha e o login está bloqueado",
        "A impressora não imprime e o monitor apagou",
        "O sistema está lento e travando depois da atualização",
    ]
    for exemplo in exemplos:
        categoria, confianca, _ = classificar(exemplo)
        print(f"{exemplo!r} -> {categoria} ({confianca:.0f}% de confiança)")

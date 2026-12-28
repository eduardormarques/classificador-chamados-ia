"""Classificador simples de chamados de suporte.

Projeto de estudo de IA/ML de Eduardo Rodrigues Marques.
Prevê a categoria de um chamado a partir da descrição, usando
palavras-chave ponderadas por categoria — uma versão didática e
transparente dos conceitos de classificação de texto.
"""
import unicodedata

PALAVRAS = {
    "Rede": ["rede", "internet", "vpn", "wifi", "conexao", "sem acesso"],
    "Acesso": ["senha", "login", "usuario", "permissao", "bloqueado", "acesso negado"],
    "Hardware": ["impressora", "monitor", "teclado", "mouse", "computador", "nao liga"],
    "Software": ["sistema", "programa", "erro", "travando", "lento", "atualizacao"],
}

SEM_CLASSIFICACAO = "Não classificado"


def normalizar(texto):
    """Minúsculas e sem acentos, para comparar texto do usuário."""
    texto = unicodedata.normalize("NFKD", (texto or "").lower())
    return "".join(c for c in texto if not unicodedata.combining(c))


def pontuar(descricao):
    """Pontuação de cada categoria para a descrição informada."""
    texto = normalizar(descricao)
    return {
        categoria: sum(1 for palavra in palavras if normalizar(palavra) in texto)
        for categoria, palavras in PALAVRAS.items()
    }


def classificar(descricao):
    """Retorna (categoria, confiança %, pontuações).

    Sem nenhuma palavra-chave reconhecida, retorna
    ("Não classificado", 0.0, pontuações) em vez de chutar uma categoria.
    """
    pontuacoes = pontuar(descricao)
    total = sum(pontuacoes.values())
    if total == 0:
        return SEM_CLASSIFICACAO, 0.0, pontuacoes
    melhor = max(pontuacoes, key=pontuacoes.get)
    confianca = round(pontuacoes[melhor] / total * 100, 1)
    return melhor, confianca, pontuacoes


if __name__ == "__main__":
    exemplos = [
        "Estou sem acesso à rede e a VPN não conecta",
        "Esqueci minha senha e o login está bloqueado",
        "A impressora não imprime e o monitor apagou",
        "O sistema está lento e travando depois da atualização",
        "Preciso de ajuda com uma dúvida geral",
    ]
    for exemplo in exemplos:
        categoria, confianca, _ = classificar(exemplo)
        print(f"{exemplo!r} -> {categoria} ({confianca:.0f}% de confiança)")

# Classificador de Chamados (IA / Machine Learning)

> Projeto de estudo de [Eduardo Rodrigues Marques](https://github.com/eduardormarques), em transição do suporte técnico para o desenvolvimento de software.

## O que faz
Recebe a **descrição de um chamado de suporte** em texto livre e prevê a categoria dele — **Rede, Acesso, Hardware ou Software** — com um percentual de confiança.

Exemplo:
```
'Estou sem acesso à rede e a VPN não conecta' -> Rede (100% de confiança)
'Esqueci minha senha e o login está bloqueado' -> Acesso (100% de confiança)
```

Quando nenhuma palavra-chave é reconhecida, o classificador responde **"Não classificado"** em vez de chutar uma categoria — comportamento importante em sistemas reais de triagem.

## Por que criei
Na minha rotina de suporte N2, a categorização correta do chamado define para qual fila ele vai. Depois da Formação Completa em Inteligência Artificial e Machine Learning, quis aplicar os conceitos de classificação de texto num problema que conheço de verdade, de forma transparente e explicável.

## Tecnologias
- Python 3 (somente biblioteca padrão)
- Normalização de texto (minúsculas, remoção de acentos) com `unicodedata`
- Testes automatizados com `unittest`

## Como executar
```bash
python3 src/classificador.py
```

## Como testar
```bash
python3 -m unittest discover -s tests -v
```
São 10 testes cobrindo as quatro categorias, texto vazio, ausência de palavras-chave e limites da confiança.

## Estrutura de pastas
```
classificador-chamados-ia/
├── src/
│   └── classificador.py      # normalização, pontuação e classificação
├── tests/
│   └── test_classificador.py # testes automatizados
└── README.md
```

## O que aprendi
Conceitos de classificação de texto, pré-processamento, pontuação ponderada por categoria e avaliação de confiança da previsão.

## Próximos passos
- Treinar um modelo real com scikit-learn usando chamados rotulados.
- Medir acurácia com conjunto de teste separado.

## Autor
**Eduardo Rodrigues Marques** — Brasília, DF ·
[GitHub](https://github.com/eduardormarques) ·
[LinkedIn](https://www.linkedin.com/in/eduardo-rodrigues-921935234) ·
eduardowork022381@gmail.com

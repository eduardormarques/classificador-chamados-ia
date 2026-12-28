# Classificador de chamados

Você escreve a descrição de um chamado do jeito que o usuário escreveria, tipo "esqueci minha senha e o login está bloqueado", e o programa sugere a categoria: Rede, Acesso, Hardware ou Software, junto com um percentual de confiança.

Fiz isso depois de terminar minha formação em IA e Machine Learning. Queria aplicar classificação de texto em alguma coisa concreta, mas sem esconder o funcionamento atrás de uma biblioteca que eu ainda não domino. Então a primeira versão é transparente de propósito: cada categoria tem uma lista de palavras-chave, o texto é normalizado (minúsculas e sem acento) e a categoria com mais pontos ganha.

Um detalhe que faço questão de manter: se nenhuma palavra conhecida aparece, a resposta é "Não classificado", com 0% de confiança. Prefiro o programa admitir que não sabe do que chutar uma categoria e mandar o chamado para a fila errada.

## Exemplo

```
'Estou sem acesso à rede e a VPN não conecta' -> Rede (100% de confiança)
'Esqueci minha senha e o login está bloqueado' -> Acesso (100% de confiança)
```

## Rodando e testando

```bash
python3 src/classificador.py
python3 -m unittest discover -s tests -v
```

Só biblioteca padrão do Python. Os 10 testes cobrem as quatro categorias, texto vazio, descrição sem palavra-chave e os limites do percentual de confiança.

## Estrutura

```
src/classificador.py        normalização, pontuação e decisão
tests/test_classificador.py
```

## Para onde quero levar

O próximo passo é treinar um modelo de verdade com scikit-learn usando chamados rotulados e medir a acurácia num conjunto separado. A versão atual serve como base de comparação: se o modelo não bater o método das palavras-chave, ele não vale a complexidade.

---

Eduardo Rodrigues Marques. Portfólio: [eduardormarques.github.io](https://eduardormarques.github.io/) · E-mail: eduardowork022381@gmail.com

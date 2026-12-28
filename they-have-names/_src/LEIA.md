# They Have Names: como mexer

- O jogo inteiro está em `../index.html`, em português.
- `../en/index.html` é gerado. Não edite na mão.
- As traduções ficam em `textos_en.json`. Depois de mudar qualquer texto, rode `python3 _src/build_en.py` dentro de `they-have-names`. Se faltar tradução, o script para e mostra o que falta.
- Mudou a fonte ou um ícone? Aumente o número em `CACHE`, no `sw.js`.
- Esta pasta começa com `_`, então o site não a publica.

## Música

`musica.mp3` é "Apple Cider", de Zane Little Music (CC0), suavizada para tocar ao fundo.
Página: https://opengameart.org/content/apple-cider
O volume é a constante `VOL`, no `index.html`.

## Efeitos

O jogo não tem efeitos sonoros, só a música. A função toca(), vazia, marca onde eles entrariam.

## Conquistas

`conquistas-1.png` tem os 68 ícones, 10 por linha, 48x48 cada, na mesma ordem da lista `ACH`. Trocou o arquivo? Mude o número no nome.

## Árvore das Sementes

`arvore-1.png` tem os 60 ícones, 10 por linha, 144x144 cada. A posição de cada um está em `NOS`, no `index.html`. Trocou o arquivo? Mude o número no nome.

# Batata Clicker: como mexer

- O jogo inteiro está em `../index.html`, em português.
- `../en/index.html` é gerado. Não edite na mão.
- As traduções ficam em `textos_en.json`. Depois de mudar qualquer texto, rode `python3 _src/build_en.py` dentro de `batata-clicker`. Se faltar tradução, o script para e mostra o que falta.
- Mudou a fonte ou um ícone? Aumente o número em `CACHE`, no `sw.js`.
- Esta pasta começa com `_`, então o site não a publica.

## Música

`musica.mp3` é "Apple Cider", de Zane Little Music (CC0), suavizada para tocar ao fundo.
Página: https://opengameart.org/content/apple-cider
O volume é a constante `VOL`, no `index.html`.

## Efeitos

`efeitos-1.wav` junta todos os efeitos; a tabela `GRAV`, no `index.html`, diz onde cada um começa. Tudo CC0.
Marimba e kalimba: https://github.com/sgossner/VCSL (Versilian Studios)
Terra e madeira: https://kenney.nl/assets/impact-sounds
As notas ficam em Si bemol maior, o tom da música. O volume é a constante `VEF`.
Trocou o arquivo? Mude o número no nome, senão quem já jogou continua com o antigo.

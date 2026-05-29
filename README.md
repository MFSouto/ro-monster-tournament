# ⚔️ RO Monster Tournament

**🇧🇷 Português** | [🇺🇸 English](#-english-version)

> Jogo de torneio estilo "escolha seu favorito" com monstros do Ragnarok Online (iRO).
> Disponível em **PT-BR** e **EN** diretamente no jogo.

🎮 **[Jogar agora →](https://mfsouto.github.io/ro-monster-tournament)**

---

## 🇧🇷 Versão em Português

### O que é?

Um jogo de navegador onde você vota nos seus monstros favoritos do Ragnarok Online (servidor iRO). A cada rodada, grupos de 10 monstros aparecem na tela — escolha quantos quiser. O torneio continua até restar até 5 sobreviventes, que formam o seu **pódio final** com 🥇🥈🥉.

### Como jogar

1. Abra o jogo no navegador
2. Clique em **▶ INICIAR**
3. Em cada grupo, clique nos monstros que você mais gosta (pode escolher vários)
4. Clique em **✓ CONFIRMAR** para avançar
5. O torneio repete até restar 5 monstros ou menos
6. Veja seu **Pódio Final**!

### Como rodar localmente

```bash
# Clone o repositório
git clone https://github.com/mfsouto/ro-monster-tournament.git
cd ro-monster-tournament

# Abra com um servidor local (necessário para carregar os sprites)
# Python 3:
python3 -m http.server 8080

# Acesse no navegador:
# http://localhost:8080
```

> ⚠️ **Atenção:** abrir o `index.html` diretamente pelo explorador de arquivos pode bloquear o carregamento dos sprites. Use um servidor local ou acesse pela versão online.

### Estrutura do projeto

```
ro-monster-tournament/
├── index.html          # Jogo principal (HTML + CSS + JS em um arquivo só)
├── sprites/            # 887 sprites GIF animados dos monstros do iRO
│   ├── 1001.gif
│   ├── 1002.gif        # (Poring ❤️)
│   └── ...
├── baixar_sprites.py   # Script para baixar/atualizar sprites
└── README.md
```

### Tecnologias

- HTML5 / CSS3 / JavaScript vanilla (sem frameworks)
- Fonte: [Press Start 2P](https://fonts.google.com/specimen/Press+Start+2P) (Google Fonts)
- Sprites: [ratemyserver.net](https://www.ratemyserver.net)
- Dados dos monstros: [Divine Pride](https://www.divine-pride.net)

### Créditos

- Sprites e nomes dos monstros © **Gravity / WarpPortal** (Ragnarok Online)
- Este projeto é um fan-game não oficial, sem fins lucrativos

---

## 🇺🇸 English Version

### What is it?

A browser-based "pick your favorite" tournament game featuring monsters from Ragnarok Online (iRO server). Each round shows groups of 10 monsters — pick as many as you like. The tournament continues until 5 or fewer survivors remain, forming your **final podium** with 🥇🥈🥉.

### How to play

1. Open the game in your browser
2. Click **▶ START**
3. In each group, click the monsters you like most (you can pick multiple)
4. Click **✓ CONFIRM** to advance
5. The tournament repeats until 5 or fewer monsters remain
6. See your **Final Podium**!

### Running locally

```bash
# Clone the repository
git clone https://github.com/mfsouto/ro-monster-tournament.git
cd ro-monster-tournament

# Serve with a local server (required for sprites to load)
# Python 3:
python3 -m http.server 8080

# Open in browser:
# http://localhost:8080
```

> ⚠️ **Note:** opening `index.html` directly from the file system may block sprite loading due to browser security policies. Use a local server or the hosted version instead.

### Project structure

```
ro-monster-tournament/
├── index.html          # Main game (HTML + CSS + JS, single file)
├── sprites/            # 887 animated GIF sprites of iRO monsters
│   ├── 1001.gif
│   ├── 1002.gif        # (Poring ❤️)
│   └── ...
├── baixar_sprites.py   # Script to download/update sprites
└── README.md
```

### Tech stack

- Vanilla HTML5 / CSS3 / JavaScript (no frameworks)
- Font: [Press Start 2P](https://fonts.google.com/specimen/Press+Start+2P) (Google Fonts)
- Sprites: [ratemyserver.net](https://www.ratemyserver.net)
- Monster data: [Divine Pride](https://www.divine-pride.net)

### Credits

- Monster sprites and names © **Gravity / WarpPortal** (Ragnarok Online)
- This is an unofficial fan project, non-commercial

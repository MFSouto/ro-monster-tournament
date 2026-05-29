# CLAUDE.md — RO Monster Tournament

Instruções persistentes para o Claude Code neste projeto.

---

## O que é este projeto

Jogo de torneio "escolha seu favorito" rodando 100% no browser, sem backend, sem framework. O jogador vota em grupos de 10 monstros do Ragnarok Online (iRO) até restar ≤5, que formam o pódio final com 🥇🥈🥉.

---

## Arquitetura

**Arquivo único:** toda a lógica está em `index.html` (HTML + CSS + JS inline). Não há build, bundler, nem dependências npm. Não criar arquivos `.js` ou `.css` separados — manter tudo no `index.html`.

**Sprites locais:** os GIFs ficam em `sprites/{id}.gif`. A função `SPRITE` aponta para esse caminho relativo. Existe um fallback para `divine-pride.net` caso o arquivo local não exista.

```js
const SPRITE    = id => `sprites/${id}.gif`;
const SPRITE_FB = id => `https://static.divine-pride.net/images/mobs/gif/${id}.gif`;
```

**Lista de monstros:** o array `ALL_MONSTERS` no `index.html` contém os 500 monstros únicos (sem nomes duplicados). Formato: `{id: number, name: string}`. IDs são os mob IDs do iRO (range 1001–1987).

---

## Decisões técnicas importantes

| Decisão | Motivo |
|---|---|
| Sprites locais, não URLs externas | iROWiki e Divine Pride bloqueiam hotlink — retornam PNG placeholder de 1439 bytes |
| Fonte dos sprites: `ratemyserver.net` | Única fonte que entrega GIFs reais com `Referer` e `User-Agent` corretos |
| Nomes: Divine Pride HTML scraping | `ratemyserver.net` bloqueia requests de HTML; a regex usada é `r'<title>\s*Divine Pride - Monster - ([^\n<]+?)\s*</title>'` com flag `re.S` |
| GIF válido: magic bytes `b'GIF'` + tamanho > 1440 bytes | ID 9999 retorna placeholder GIF de 1439 bytes — threshold correto |
| `ALL_MONSTERS` deduplicado por nome | Muitos IDs diferentes compartilham o mesmo nome (variantes de cor/instância); mantém apenas o de menor ID |

---

## Internacionalização (i18n)

O jogo suporta PT-BR e EN. **Não usar strings hardcoded** nos textos da UI — usar sempre o objeto de traduções `T` e a função `tr()`:

```js
let lang = 'pt';         // idioma atual
function tr(){ return T[lang]; }
function toggleLang(){ lang = lang==='pt'?'en':'pt'; ... }
```

Ao adicionar qualquer texto novo na UI, adicionar as duas versões em `T.pt` e `T.en` antes de usar.

---

## Fluxo do jogo

```
Intro → startTournament() → renderGroup() (loop)
                                    ↓
                             confirmGroup()
                                    ↓
                    (sobreviventes ≤ 5?) → showPodium()
                                    ↓ não
                             nova rodada (round++)
```

- Grupos de 10 monstros sorteados aleatoriamente
- O jogador seleciona ≥1 favorito por grupo
- Ao terminar todos os grupos da rodada: se ≤5 sobreviventes → pódio; senão → nova rodada com os sobreviventes
- Estado global: `groups`, `groupIndex`, `selected` (Set de IDs), `survivors`, `round`, `totalGroups`, `groupsDone`

---

## Convenções de código

- **CSS:** classes com nomes curtos em kebab-case, sem prefixos. Estilos inline no `<style>` do `index.html`.
- **JS:** vanilla ES6+, sem `var`, sem jQuery. Funções nomeadas no escopo global (não há módulos).
- **Sem comentários** exceto quando o motivo não é óbvio (ver regras do projeto).
- **Sem `console.log`** no código final.
- **Sem frameworks** — não sugerir React, Vue, etc.

---

## Hospedagem

- **Repo:** https://github.com/MFSouto/ro-monster-tournament
- **Live:** https://MFSouto.github.io/ro-monster-tournament
- GitHub Pages servindo `main` branch, raiz `/`
- Após qualquer `git push`, o Pages atualiza automaticamente em ~1 min

---

## Download de sprites (`baixar_sprites.py`)

Script utilitário para baixar/atualizar sprites. **Não é executado no servidor** — apenas para manutenção local.

- Fonte: `https://www.ratemyserver.net/mobs/{id}.gif`
- Requer `Referer: https://www.ratemyserver.net/` e `User-Agent` de browser real
- Rate limit: usar delay ≥ 0.5s ou `ThreadPoolExecutor` com semáforo (max 8 workers)
- Validação: checar magic bytes `b'GIF'` e tamanho > 1440 bytes

---

## O que NÃO fazer

- Não criar `index.js`, `style.css` ou qualquer arquivo separado
- Não adicionar frameworks ou bundlers
- Não usar `innerHTML` com dados do usuário (risco XSS)
- Não commitar o arquivo `ro-tournament.html` (é a cópia antiga de desenvolvimento, não a versão publicada)
- Não alterar o `ALL_MONSTERS` manualmente — usar scripts para garantir consistência

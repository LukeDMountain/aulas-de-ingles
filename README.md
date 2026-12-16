# Let's Speak English! · Aulas de inglês com a Geovanna

Landing page estática (HTML, CSS e JS puros), sem build e sem servidor.

## Rodar no computador

```
python3 servidor.py 8082
```
Abra http://127.0.0.1:8082/

## O que dá para trocar

No fim do `index.html`, no bloco `CONFIG`:
- `whatsapp`: número com DDI e DDD, só números (hoje `5561993386100`).
- `mensagem`: texto que abre no WhatsApp pelos botões gerais.

Preços: nos atributos `data-mes` e `data-aula` de cada `<strong data-price>` na seção "Investment".

## Publicar (GitHub Pages)

1. Settings → Pages → Source: "Deploy from a branch", branch `main`, pasta `/ (root)`.
2. Em 1 a 2 minutos o site fica em https://lukedmountain.github.io/aulas-de-ingles/
3. Domínio próprio (opcional): registre o domínio, crie os registros DNS do GitHub Pages e preencha "Custom domain" na mesma tela.

## Arquivos

- `index.html`: a página inteira.
- `img/`: recortes dos gatos (vindos do design do Canva).
- `vendor/`: GSAP, ScrollTrigger e Lenis (animações e rolagem suave).
- `servidor.py`: servidor local só para testes.

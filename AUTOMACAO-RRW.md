# RRW — Recebimento automatizado de mídias

Este repositório recebe imagens e vídeos **a partir de uma URL HTTPS temporária ou permanente**. O objetivo é eliminar o envio manual de arquivos ao GitHub quando já há uma URL acessível.

## Fluxo operacional

1. Criar `instagram/entrada/<slug>.json` com o endereço HTTPS da mídia já aprovada.
2. GitHub Actions executa `.github/workflows/importar-midias-rrw.yml`.
3. `scripts/importar_midias_rrw.py` baixa a mídia, converte imagens para JPG 1080x1350 sem recortar a arte e preserva vídeos MP4.
4. Os arquivos são versionados em `instagram/publicacoes/<slug>/`; o Cloudflare Pages os disponibiliza em `https://rrw-midia-instagram.pages.dev/instagram/publicacoes/<slug>/<nome>.jpg` (ou MP4).
5. **A publicação no Instagram NÃO é automática.** Só deve acontecer após autorização do responsável, por meio da integração do Instagram, com confirmação de ID.

## Modelo de entrada

```json
{
  "slug": "publicacao-exemplo-2027",
  "assets": [
    {"name": "01-capa", "type": "image", "url": "https://exemplo.com/arte.png"},
    {"name": "02-video", "type": "video", "url": "https://exemplo.com/video.mp4"}
  ]
}
```

Usar no máximo 10 itens. Tipos aceitos: `image` (JPEG ou PNG de origem) e `video` (MP4). Cada arquivo até 25 MB. Só URLs HTTPS. Nomes do tipo `a-z`, `0-9` e hifens.

Uma URL temporária precisa continuar válida até o GitHub Actions baixá-la. O fluxo **ainda depende de obter uma URL HTTPS acessível** para cada arquivo criado dentro do ChatGPT; não consegue ler automaticamente o `sandbox:/mnt/data` local do ChatGPT. O conector Instagram pode fornecer links temporários quando houver transferência de arquivo suportada. Nunca presumir que o arquivo foi hospedado sem validar o resultado.

## Identidade e segurança

Preservar o logotipo oficial `assets/rrw-logo.png`. Não modificar o projeto Vistoria Justa. Não postar automaticamente em Instagram sem autorização. O envio de manifesto para GitHub não autoriza divulgação pública além da hospedagem técnica das imagens previamente aprovadas.

## Teste

`instagram/entrada/teste-integracao-rrw.json` contém imagem já publicada no Cloudflare e é usado para validar a importação. O resultado esperado é `instagram/publicacoes/teste-integracao-rrw/01-validacao.jpg`.

## Transferência direta do ChatGPT (testada)

Uma ferramenta conectada ao Instagram pode receber os arquivos de imagem presentes nesta conversa usando o caminho de arquivo local, sem intervenção manual, e devolver uma URL HTTPS temporária (30 minutos). O ChatGPT pode então escrever o manifesto JSON no GitHub por sua integração e o GitHub Actions baixa a mídia antes que a URL expire. O arquivo final permanece no repositório e no Cloudflare Pages.

Teste de imagem enviada pelo usuário: `instagram/entrada/teste-direto-chatgpt.json` -> `instagram/publicacoes/teste-direto-chatgpt/01-capa.jpg`.
Teste de imagem gerada pelo ChatGPT: `instagram/entrada/teste-arte-gerada-chatgpt.json` -> `instagram/publicacoes/teste-arte-gerada-chatgpt/01-natal.jpg`.

## Artes geradas sem depender de upload

Para cards feitos inteiramente em texto, formas vetoriais e marca oficial, o ChatGPT pode escrever um arquivo SVG em `instagram/fontes/<slug>.svg`. O workflow `.github/workflows/gerar-artes-svg-rrw.yml` converte automaticamente para `instagram/publicacoes/<slug>/01-arte.jpg` e aplica `assets/rrw-logo.png`. O arquivo `modelo-teste.svg` é uma demonstração técnica e não deve ser postado.

**Nunca confundir hospedagem com publicação:** só executar a API de publicação do Instagram após autorização explícita para aquela postagem.

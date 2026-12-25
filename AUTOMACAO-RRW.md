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

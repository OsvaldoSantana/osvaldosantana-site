# Site profissional · Osvaldo Santana

![Estado: site implementado](https://img.shields.io/badge/estado-implementado-16a34a) ![HTML](https://img.shields.io/badge/linguagem-HTML-334155) ![CSS e JavaScript](https://img.shields.io/badge/interface-CSS_e_JavaScript-334155) ![Sem build](https://img.shields.io/badge/execu%C3%A7%C3%A3o-sem_build-334155)

**Apresentação dos serviços de avaliação de imóveis e vistoria cautelar em Goiânia e região, com orientação inicial e caminhos de contato.** O site é uma página estática: HTML, CSS e JavaScript ficam juntos em `index.html`.

[Prévia local](#como-abrir-localmente) · [Mapa dos arquivos](#mapa-dos-arquivos) · [Guia de manutenção](docs/MANUTENCAO.md) · [Planejamento](#visão-e-planejamento)

## Para quem serve

O visitante encontra a apresentação dos serviços, um exemplo de laudo, informações do atendimento e contato por WhatsApp ou e-mail. O responsável pela manutenção encontra neste repositório a página, imagens, fontes tipográficas e configuração de publicação.

O site foi apresentado originalmente como `osvaldosantana.eng.br`. A URL canônica registrada no HTML, no sitemap e no robots usa `https://www.osvaldosantana.eng.br/`.

## Estado atual

| Parte | Situação | Evidência |
| --- | --- | --- |
| Apresentação, orientação e contatos | 🟢 Implementados | `index.html` |
| Laudo de exemplo | 🟢 Arquivo disponível | `laudo-exemplo.pdf`; o README original o identifica como fictício |
| Imagens e fontes locais | 🟢 Versionadas | `img/`, `fonts/` e ícones da raiz |
| Metadados de busca e compartilhamento | 🟢 Presentes | HTML, `robots.txt` e `sitemap.xml` |
| Publicação | 🔵 Fluxo documentado com Vercel/main | `vercel.json` e guia de manutenção |
| Evoluções e manutenção contínua | 🟡 A definir | Não há roadmap de produto ou cadência de revisão formalizada |

> [!NOTE]
> Não há etapa de compilação, `package.json` ou backend de aplicação neste repositório. A interação de orientação é executada no navegador; o contato segue para os serviços indicados nos links.

## Como abrir localmente

Com Git e Python disponíveis:

```bash
git clone https://github.com/OsvaldoSantana/osvaldosantana-site.git
cd osvaldosantana-site
python -m http.server 8000 --bind 127.0.0.1
```

Abra <http://127.0.0.1:8000>. Para encerrar o servidor, pressione `Ctrl+C`. Também é possível usar outro servidor estático de sua preferência, mantendo a raiz do projeto como diretório publicado.

### Percurso de conferência

1. Leia a apresentação em uma tela larga e em uma tela estreita.
2. Experimente as opções do orientador de documento e confira a resposta exibida.
3. Abra o laudo de exemplo e as seções da página.
4. Confira o destino dos links de contato, sem precisar enviar uma mensagem.

O [guia de manutenção](docs/MANUTENCAO.md) explica onde editar cada informação e o que conferir antes de publicar.

## Mapa dos arquivos

| Local | Conteúdo e papel |
| --- | --- |
| [index.html](index.html) | Conteúdo, estilos, interações e metadados da página |
| `fonts/` | Fontes Barlow e Barlow Semi Condensed servidas localmente |
| `img/` | Retrato, imagem social e ícone |
| [laudo-exemplo.pdf](laudo-exemplo.pdf) | Exemplo consultável pelo visitante |
| `favicon-32.png`, `apple-touch-icon.png` | Ícones usados por navegador e dispositivos |
| [vercel.json](vercel.json) | Cache de fontes e cabeçalhos HTTP |
| [robots.txt](robots.txt), [sitemap.xml](sitemap.xml) | Orientações de indexação e URL da página |
| `google3b511a3f2a71d952.html` | Arquivo de verificação do domínio |
| [docs/MANUTENCAO.md](docs/MANUTENCAO.md) | Guia para editar, conferir e publicar |

## Publicação

O fluxo documentado publica a branch `main` pela Vercel. Confira a implantação correspondente depois de integrar uma alteração. O [vercel.json](vercel.json) contém cache e cabeçalhos; **não contém regra de redirecionamento entre os domínios com e sem `www`**. Essa configuração deve ser conferida no provedor de hospedagem/domínio.

## Visão e planejamento

A função atual é apresentar os serviços e facilitar um contato orientado. A evolução além dessa função está **a definir**.

| Frente | Estado | Decisão necessária |
| --- | --- | --- |
| Apresentação e contato | 🟢 Implementados | Manter informações coerentes entre seções e metadados |
| Guia para manutenção | 🟢 Documentado | Usar o percurso de conferência em cada alteração |
| Novas páginas ou funcionalidades | 🟡 A definir | Confirmar necessidade, público e escopo antes de implementar |
| Rotina de revisão | 🟡 A definir | Definir responsável e frequência para revisar conteúdo e links |
| Direitos de distribuição | 🟡 A definir | Definir licença geral e reunir os termos aplicáveis a fontes e ativos |

## Como contribuir

Abra uma proposta ou correção com a seção afetada, o problema e a evidência. Para ajustes de página, envie capturas em tela larga e estreita. Para texto de serviço, valores ou informações profissionais, confirme a formulação com o titular antes de publicar. Mantenha discussões respeitosas e não inclua dados de clientes em exemplos.

## Licença

Não há licença geral de distribuição definida. As condições de código, textos, fotografias, exemplo de laudo e fontes precisam ser consideradas separadamente. A licença permanece **a definir**.

---

**Legenda visual:** 🟢 Implementado/evidenciado · 🔵 Em andamento documentado · 🟡 Pendente/a definir · 🟣 Experimental · 🔴 Bloqueio/cuidado concreto. A cor sempre acompanha uma descrição textual.

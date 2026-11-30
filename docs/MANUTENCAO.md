# Como manter o site

[← Voltar ao início](../README.md)

## Uma página, três responsabilidades

| Parte de `index.html` | Responsabilidade | Exemplo de alteração |
| --- | --- | --- |
| HTML | Conteúdo, seções, links e estrutura | Ajustar a descrição de um serviço |
| CSS no bloco de estilos | Tipografia, cores, espaçamento e adaptação de tela | Melhorar leitura em celular |
| JavaScript no bloco de scripts | Orientação interativa e montagem dos links de WhatsApp | Ajustar uma resposta do orientador |

O navegador baixa os arquivos estáticos e executa a interação localmente. A página usa links para WhatsApp e e-mail; não há servidor próprio de recebimento de formulários no repositório.

## Onde editar

| Necessidade | Lugares que precisam permanecer coerentes |
| --- | --- |
| Texto de um serviço | Seção correspondente e respostas do orientador, quando relacionadas |
| Telefone ou contato | Links existentes, constante `FONE` e dados estruturados do HTML |
| Título e apresentação | `<title>`, descrição, cabeçalhos e metadados de compartilhamento |
| Imagem social | `img/og.png` e referências Open Graph no HTML |
| Fonte tipográfica | Arquivos em `fonts/` e declarações `@font-face` |
| Exemplo de laudo | `laudo-exemplo.pdf` e os links que o abrem |
| Domínio canônico | HTML, `robots.txt`, `sitemap.xml` e configuração do provedor |

> [!TIP]
> Use a busca do editor para localizar todas as ocorrências do dado alterado. Um telefone pode aparecer tanto no texto visível quanto na montagem de um link.

## Conferência antes de publicar

| Área | Resultado esperado |
| --- | --- |
| Navegação | Seções e âncoras levam ao lugar anunciado |
| Responsividade | Textos e controles legíveis em tela larga e estreita |
| Teclado | Links e controles acessíveis com Tab; foco identificável |
| Interação | Cada alternativa do orientador apresenta resposta coerente |
| Arquivos | PDF, fontes e imagens carregam sem caminhos ausentes |
| Contatos | Destinos corretos, sem necessidade de enviar mensagens no teste |
| Conteúdo | Valores, condições e informações profissionais confirmados pelo titular |

Esse roteiro é uma verificação manual. Não há suíte automatizada de frontend configurada.

## Publicação e cache

O fluxo documentado usa Vercel com a branch `main`. Para conferir uma mudança, relacione o commit à implantação e inspecione o resultado publicado.

`vercel.json` define cache longo e `immutable` para `/fonts/`, além dos cabeçalhos `X-Content-Type-Options` e `Referrer-Policy`. Se os bytes de uma fonte forem trocados, use um novo nome de arquivo e ajuste a referência para evitar que o navegador continue servindo uma cópia antiga.

A regra de redirecionamento de domínio não está nesse arquivo. Confira o painel do provedor antes de descrever um redirecionamento como configurado.

## Preservar e evoluir

- Preserve o arquivo de verificação do Google, salvo decisão de substituição.
- Preserve a identidade e o conteúdo aprovado ao reorganizar a documentação.
- Reúna a origem e os textos de licença de fontes e ativos antes de definir redistribuição do conjunto.
- Registre propostas de novas páginas com problema, público e critério de aceitação; prioridades e datas ainda estão a definir.

## Glossário rápido

| Termo | Significado |
| --- | --- |
| Estático | O servidor entrega arquivos prontos; não monta a página com um backend próprio |
| Build | Etapa que compila ou transforma código; este projeto não a exige |
| URL canônica | Endereço indicado como referência principal da página |
| Sitemap | Lista de URLs para mecanismos de busca |
| Open Graph | Metadados usados para prévias de links |
| Cache | Cópia de um arquivo que pode ser reutilizada para carregar mais rápido |

<a id="readme-top"></a>

<div align="center">

| [English](./style_guide.md) · [Português](./style_guide.pt-BR.md) |

# Guia de Estilo

*Demonstração de componentes, referência editorial e revisão local.*

</div>

<div align="center">

[Fonte editorial aprovada e revisão local](#approved-editorial-source-and-local-review) · [Contato](#contact)

</div>

---

O Style Guide é um consumidor do builder canônico e dos componentes compartilhados, não uma segunda biblioteca de componentes. Utiliza os serviços existentes de tema, localização, movimento e recursos. A folha de estilos de layout exclusiva do guia organiza amostras demonstrativas e exibe tokens semânticos de cor; nunca define estilos de componentes compartilhados ou valores de tema.

O tipo explícito de página `style_guide` é reservado para `style-guide/index.html`; usa o mesmo plano de páginas, validação de rotas, estrutura canônica e cópia de recursos das demais páginas. A página usa as dez seções declaradas do guia e seus textos bilíngues de exemplo. Seu recurso de layout é selecionado somente quando essa página é declarada. Builds comuns omitem exemplos, layout e script exclusivos do guia; a seleção do runtime Plotly.js opcional depende dos consumidores declarados. Herdam as mudanças compartilhadas aprovadas: tagline institucional bilíngue, logo oficial, política nativa de links externos, sublinhados de links de retorno e âncora do topo do documento, seleção por rolagem sensível ao rodapé, navegação compacta e menus aninhados, expansíveis indexados e arte Search-to-X, apresentação de ícones animados, layout de referências de relatório e adaptador Plotly. O guia é uma única página editorial; capa, índice de capítulos, exemplos e layout reutilizam as fundações visuais existentes. Nenhum novo serviço de runtime é introduzido.

O guia demonstra fundações, títulos editoriais, links e ações, primitivas analíticas, movimento e expansão nativa. Os exemplos de links usam fragmentos correspondentes do guia ou seções correspondentes do cenário local da Landing. Setas de carrossel independentes são omitidas até que o carrossel funcional canônico seja composto no guia. Números e textos são ilustrativos. O guia também compõe o catálogo canônico, carrossel de dois slides, controles de evidências, marquee e todos os 56 exemplos de badges do catálogo ativo. Copia esses arquivos SVG somente para um guia explicitamente declarado, nunca para builds comuns. Ambas as versões de idioma de badges de status são exibidas como exemplos, não resultados de validação. Direitos das artes permanecem pendentes. O guia adiciona exemplos reais de gráficos Plotly de linha e heatmap, prévia de paletas canônicas, prévias de artefatos sintéticos CSV/JSON e demonstração local de estado de envio sem transporte. O guia seleciona o runtime Plotly.js opcional compartilhado (4.1.1), originário do Plotly.py 7.1.0 fixado; a licença MIT da tag upstream e o digest de origem estão registrados nos [avisos globais de terceiros](../LICENSE.pt-BR.md#third-party-notices). O adaptador exclusivo do guia chama a API existente de estado de envio e não é responsável por comportamento compartilhado. Rotas técnicas de cenários da Landing/legais são somente para revisão local; não implicam transporte real de contato ou páginas legais de produção.

O guia editorial é versionado e tem aceite visual local (consulte Fonte editorial aprovada e revisão local abaixo). A aprovação local do guia atual e dos consumidores integrados Landing e Bike Sharing não implica deploy de produção ou liberação de direitos de terceiros. O plano público exclui o guia.

Âncoras web canônicas usam um alvo não fixo no topo do documento. Destinos HTTPS absolutos abrem em aba separada com noopener e noreferrer; rotas relativas, fragmentos, mailto e downloads locais preservam comportamento nativo. Essa política é renderizada pela macro de navegação compartilhada, não por listener em runtime. O cabeçalho canônico usa a mesma imagem oficial da estrutura que o rodapé, com rótulo de link acessível localizado.

Ambos os links de retorno usam o sublinhado direcional compartilhado, oculto em repouso e animado em hover ou foco por teclado, no mesmo destaque semântico do rótulo que entra. Somente o eixo de substituição do rótulo difere. Configurações de movimento reduzido continuam respeitadas.

A navegação por rolagem mantém a última seção até que o rodapé canônico ocupe estritamente mais da metade da área visível abaixo do cabeçalho fixo. O controlador existente de rolagem limpa a seleção de seção enquanto o rodapé predomina e a restaura na rolagem inversa; um rodapé curto não limpa a seleção apenas porque o documento chegou ao fim.

O guia apresenta expansíveis indexados nativos independentes e exclusivos. O controlador compartilhado Search-to-X é responsável pela reprodução; o agrupamento nativo details é responsável pela exclusividade. Navegadores modernos animam a altura intrínseca dos painéis, enquanto mecanismos não suportados preservam comportamento nativo. Rótulos de grupos de referências ficam fora de suas superfícies. SVGs sintéticos de evidências e faixas de paletas usam o catálogo canônico e não representam resultados reais de projetos. O contexto de apresentação específico do guia é isolado em tools/style_guide.py.

Exemplos de badges usam uma grade editorial compacta com grupos de idioma alinhados. Somente links de seção no menu compacto do Header usam a variante de canto da primitiva canônica de seta; links editoriais, ações radiais e todos os demais links mantêm a arte diagonal original. Ambas as variantes compartilham o movimento existente. Expansíveis aninhados usam a camada superior nativa para posicionamento lateral quando há espaço suficiente; caso contrário, a mesma árvore de menu suporta entrada em submenus e retorno. SVGs alternativos Search-to-X são removidos da renderização sempre que o player está pronto.

As observações dos exemplos originam-se em `style_guide/samples/observations.csv`: o gráfico de linha e as contagens de observações/séries exibidas derivam dele. O JSON de resumo e SVGs de evidências são outputs gerados dos exemplos; regenere-os ao alterar o CSV. O build rejeita um resumo desatualizado. O heatmap e a tabela analítica são exemplos ilustrativos separados. O cenário de envio está fora de um formulário e não tem transporte; seu estado de sucesso é uma confirmação local de teste explicitamente selecionada, nunca uma confirmação real do servidor.

O exemplo sintético de Selected Projects inclui uma sequência compacta Plotly de linha/barra usando o frame de evidência canônico e payload de gráfico; o segundo exemplo mantém variantes de imagem. Ambos são demonstrações, não novos projetos de Portfolio. Entradas JSON do guia usam o leitor estrito compartilhado, e imagens de paletas consomem a macro canônica de recursos.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="approved-editorial-source-and-local-review"></a>

## Fonte editorial aprovada e revisão local

`style_guide/editorial.json` contém a página editorial bilíngue de dez seções com exemplos compactos aprovados localmente. O arquivo é conteúdo de página, não uma nova implementação de layout ou componente. Use essa fonte para revisão editorial; planos sintéticos permanecem somente cenários de teste. O plano comum de publicação do Portfolio omite deliberadamente o guia interno.

A partir da raiz PUC, com o ambiente Python existente ativo, crie um plano isolado em Downloads e execute o build pelo builder canônico:

<details>
<summary><strong>Reproduzir o build local do Style Guide</strong></summary>

```bash
WORK=$(mktemp -d "$HOME/Downloads/ep-style-guide-XXXXXX")
export WORK
python -B - <<'PYCODE'
import json, os
from pathlib import Path
plan = json.loads(Path('04_Projetos/config/site-plan.json').read_text(encoding='utf-8'))
page = json.loads(Path('ep-brand-assets/style_guide/editorial.json').read_text(encoding='utf-8'))
assert not any(p['kind'] == 'style_guide' for p in plan['pages'])
plan['pages'].append(page)
(Path(os.environ['WORK']) / 'editorial-plan.json').write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding='utf-8')
PYCODE
python -B ep-brand-assets/tools/builder.py --source 04_Projetos \
  --plan "$WORK/editorial-plan.json" --output "$WORK/site" --complete-site
```

</details>

O guia está disponível em `style-guide/index.html` dentro desse build local. Nenhuma rota pública ou deploy é autorizado por este comando. Os exemplos legais e de contato permanecem demonstrações, não aprovação de lançamento.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
## Contato

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Vamos nos conectar e trocar ideias e oportunidades.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->

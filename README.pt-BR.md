<a id="readme-top"></a>

<div align="center">

# Design System

<p align="center"><a href="./README.md">Read in English</a></p>

*Identidade visual, componentes compartilhados e infraestrutura de apresentação para o ecossistema EP.*

</div>

---

<a id="overview"></a>

### Visão Geral

O Design System é a fonte canônica dos tokens de design, da identidade visual, dos componentes de interface e das ferramentas de construção usados pelo Portfolio e pela Knowledge Base. Centraliza tipografia, temas, localização e recursos de apresentação para o site, os relatórios e a documentação em Markdown.

Mantenha os dados, as análises e os conteúdos específicos nos projetos consumidores. Reutilize os componentes deste repositório em vez de manter cópias locais.

---

<a id="visual-identity"></a>

### Identidade Visual

A identidade institucional reúne o logotipo EP, grafite e cobre, tipografia Manrope e Inter, ícones e animações. O sistema cromático analítico é independente da marca.

<div align="center">

<img src="./assets/logos/logo_initials.png" width="64" alt="EP logo" />

</div>

Consulte os [tokens de identidade e tipografia](./styles/foundations.css).

- [Biblioteca de Animações](./docs/animations.md#portugues)
- [Biblioteca de Badges](./docs/badges.md#portugues)

---

<a id="ecosystem-documentation"></a>
<a id="shared-components"></a>
<a id="technical-documentation"></a>
<a id="themes-and-internationalization"></a>

### Documentação Técnica

Consulte os guias para integrar componentes e validar seus contratos.

| Componente | Guia |
| --- | :---: |
| **Builder**<br>Composição estática, recursos e rotas. | [Consultar](./docs/builder.md#portugues) |
| **Catálogo**<br>Registro e metadados de projetos. | [Consultar](./docs/catalog.md#portugues) |
| **Validação**<br>Contratos de build e validação de schemas. | [Consultar](./docs/validation.md#portugues) |
| **Layout**<br>Grades e contêineres responsivos. | [Consultar](./docs/layout.md#portugues) |
| **Editorial**<br>Tipografia, hierarquia e introdução de projetos. | [Consultar](./docs/editorial.md#portugues) |
| **Botões e Ações**<br>Controles de ação e avisos localizados. | [Consultar](./docs/buttons.md#portugues) |
| **Cards e Interações**<br>Cards, filtros e interação do catálogo. | [Consultar](./docs/interactive.md#portugues) |
| **Expansão e Busca**<br>Controles reutilizáveis de expansão e busca. | [Consultar](./docs/disclosure.md#portugues) |
| **Navegação**<br>Links, menus e estados de navegação. | [Consultar](./docs/navigation.md#portugues) |
| **Cabeçalho e Rodapé**<br>Estrutura compartilhada e navegação social. | [Consultar](./docs/shell.md#portugues) |
| **Apresentação**<br>Serviços compartilhados de tema, idioma e recursos. | [Consultar](./docs/presentation.md#portugues) |
| **Movimento**<br>Transições, animações de entrada e movimento reduzido. | [Consultar](./docs/motion.md#portugues) |
| **Componentes Analíticos**<br>Métricas, composições de evidências e tabelas. | [Consultar](./docs/analytical.md#portugues) |
| **Plotly**<br>Apresentação e localização de gráficos. | [Consultar](./docs/plotly.md#portugues) |
| **Conteúdo de Relatório**<br>Conteúdo dos projetos e evidências autorizadas. | [Consultar](./docs/report_content.md#portugues) |
| **Seções de Relatório**<br>Conclusões, outputs e referências. | [Consultar](./docs/report_sections.md#portugues) |
| **Landing**<br>Composição da página institucional. | [Consultar](./docs/landing.md#portugues) |
| **Serviço de Contato**<br>Validação do formulário, prevenção de abuso e envio autenticado. | [Consultar](./docs/contact.md#portugues) |

<a id="testing-and-validation"></a>

Siga o [guia de validação](./docs/validation.md#integrated-validation-and-release-gates-pt-br) para preparar o ambiente e executar a regressão integrada. A CI verifica contratos e evidências salvas, sem treinar modelos, executar notebooks ou publicar alterações. O aceite visual e funcional é independente.

---

<a id="directory-structure"></a>
<a id="usage-and-integration"></a>

### Estrutura de Diretórios

Clone o repositório completo:

```bash
git clone https://github.com/eduardojr-pereira/design-system.git
cd design-system
```

Consulte o [guia de instalação](./CONTRIBUTING.md#setup-pt-br). As dependências de build estão em [`requirements.txt`](./requirements.txt) e as de validação em [`.github/validation/requirements.txt`](./.github/validation/requirements.txt). As dependências analíticas pertencem aos projetos consumidores.

Para integrar o builder, use uma [revisão imutável aprovada](./docs/builder.md#immutable-consumption-pt-br). Verifique os consumidores antes de renomear recursos. Consulte o índice técnico acima para os demais contratos.

<details>
<summary><strong>Árvore do repositório (diretórios selecionados)</strong></summary>

```text
design-system/
├── .github/
│   ├── validation/
│   └── workflows/
├── assets/
├── components/
│   └── web/
├── config/
├── docs/
├── schemas/
├── scripts/
├── services/
│   └── contact/
├── styles/
├── templates/
├── tests/
├── tools/
├── CONTRIBUTING.md
├── LICENSE.md
├── README.md
├── README.pt-BR.md
├── SECURITY.md
└── requirements.txt
```

</details>

---

<a id="related-repositories"></a>
<a id="license"></a>
<a id="scientific-colour-maps--licença-mit"></a>

### Licenciamento

O código-fonte autoral é licenciado sob a [Licença MIT](./LICENSE.md#mit-pt-br), e a documentação técnica e editorial autoral sob [CC BY-NC 4.0](./LICENSE.md#cc-by-nc-4-0-pt-br).

A [identidade visual EP](./LICENSE.md#brand-identity-pt-br) tem todos os direitos reservados. Materiais de terceiros permanecem sujeitos aos respectivos termos, incluindo [Scientific Colour Maps](./LICENSE.md#scientific-colour-maps-pt-br). Consulte a [Licença](./LICENSE.md#portugues) para detalhes e atribuições.

---

### Contribuições e Segurança

Contribuições são bem-vindas. Consulte as [Diretrizes de Contribuição](./CONTRIBUTING.md#portugues) antes de abrir issues ou pull requests.

Para relatar vulnerabilidades, siga a [Política de Segurança](./SECURITY.md#portugues).

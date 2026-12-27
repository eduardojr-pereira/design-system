<a id="readme-top"></a>

<div align="center">

# Design System

<p align="center"><a href="./README.md">Read in English</a></p>

*Identidade visual, componentes compartilhados e infraestrutura de apresentação para o ecossistema EP.*

</div>

---

<a id="overview"></a>

### Visão Geral

Design System é a fonte canônica da identidade visual e da infraestrutura compartilhada de apresentação do ecossistema EP. Centraliza tokens de design, tipografia, temas, mecanismos de interface bilíngue, ativos visuais, componentes e renderizadores para o portfólio interativo, os relatórios de projetos e os READMEs profissionais.

Os projetos consumidores mantêm seus próprios dados, análises e conteúdos específicos. Os componentes compartilhados são mantidos neste repositório, evitando duplicação entre repositórios.

A infraestrutura institucional inclui um serviço de contato, desabilitado na configuração institucional e implantado independentemente da composição estática.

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

Os guias bilíngues descrevem as responsabilidades, os componentes e os contratos de integração.

| Componente | Guia |
| --- | :---: |
| **Builder**<br>Composição estática, recursos e rotas. | [Consultar](./docs/builder.md#portugues) |
| **Catálogo**<br>Registro e metadados de projetos. | [Consultar](./docs/catalog.md#portugues) |
| **Validação**<br>Contratos de build e validação de schemas. | [Consultar](./docs/validation.md#portugues) |
| **Layout**<br>Grid e contêineres responsivos. | [Consultar](./docs/layout.md#portugues) |
| **Editorial**<br>Tipografia, hierarquia e introdução de projetos. | [Consultar](./docs/editorial.md#portugues) |
| **Botões e Ações**<br>Controles de ação e avisos localizados. | [Consultar](./docs/buttons.md#portugues) |
| **Cards e Interações**<br>Cards, filtros e interação do catálogo. | [Consultar](./docs/interactive.md#portugues) |
| **Expansão e Busca**<br>Controles reutilizáveis de expansão e busca. | [Consultar](./docs/disclosure.md#portugues) |
| **Navegação**<br>Links, menus e estados de navegação. | [Consultar](./docs/navigation.md#portugues) |
| **Header e Footer**<br>Shell compartilhado, navegação social. | [Consultar](./docs/shell.md#portugues) |
| **Apresentação**<br>Serviços compartilhados de tema, idioma e recursos. | [Consultar](./docs/presentation.md#portugues) |
| **Movimento**<br>Transições, animações de entrada e movimento reduzido. | [Consultar](./docs/motion.md#portugues) |
| **Analítico**<br>Métricas, composições de evidências e tabelas. | [Consultar](./docs/analytical.md#portugues) |
| **Plotly**<br>Apresentação e localização de gráficos. | [Consultar](./docs/plotly.md#portugues) |
| **Conteúdo de Relatório**<br>Conteúdo dos projetos e evidências autorizadas. | [Consultar](./docs/report_content.md#portugues) |
| **Seções de Relatório**<br>Conclusões, outputs e referências. | [Consultar](./docs/report_sections.md#portugues) |
| **Landing**<br>Composição da página institucional. | [Consultar](./docs/landing.md#portugues) |
| **Contact Service**<br>Validação do formulário, prevenção de abuso e envio autenticado. | [Consultar](./docs/contact.md#portugues) |

<a id="testing-and-validation"></a>

O [guia de validação](./docs/validation.md#integrated-validation-and-release-gates-pt-br) descreve a preparação do ambiente isolado, os testes locais e o gate integrado. A CI valida contratos e evidências salvas (sem ajuste de modelos ou execução de notebooks); não publica alterações. Testes técnicos não substituem o aceite visual e funcional da publicação.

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

O consumidor mantém dados, análises e conteúdo específico de cada projeto. Consulte o [contrato do builder](./docs/builder.md#immutable-consumption-pt-br), o [catálogo de projetos](./docs/catalog.md#portugues), os [serviços de apresentação](./docs/presentation.md#portugues), os [recursos de perfil e compartilhamento](./docs/presentation.md#profile-and-sharing-assets-pt-br) e a [integração do serviço de contato](./docs/contact.md#portugues). A configuração e os gates de validação e liberação estão no [guia de validação](./docs/validation.md#integrated-validation-and-release-gates-pt-br). Verifique os consumidores antes de renomear recursos; a geração local não publica alterações.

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

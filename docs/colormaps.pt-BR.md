<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./colormaps.md">Read in English</a></p>

<div align="center">

# Sistema Cromático

*Classificação semântica das cores, seleção de paletas e aplicações analíticas.*

</div>

<div align="center">

[Visão Geral](#overview) · [Seleção de paletas](#palette-selection) · [Acessibilidade](#accessibility) · [Aplicação analítica](#application) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Scientific Colour Maps 9.0.0 — Fabio Crameri, [aviso MIT](../LICENSE.pt-BR.md#scientific-colour-maps). DOI: https://doi.org/10.5281/zenodo.24343380. Método: https://doi.org/10.1038/s41467-020-19160-7.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="palette-selection"></a>

### Seleção de paletas

Primeiro, classifique a variável representada por cores: categorias independentes → categórica; magnitude ordenada → sequencial; referência central significativa → divergente; domínios ordenados distintos → multissequencial; valores periódicos → cíclica. Escolha a representação contínua ou discreta conforme o caso. Paletas principais: EP Muted Pastel, Nuuk, Vik, Fes, VikO. Alternativas: LipariS adaptada, Lipari, Delphi; Ston para divergência com centro escuro. Preserve as amostras RGB oficiais e documente limites, direção e ponto médio. Não altere as escalas científicas apenas em função da mudança do tema da interface.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="accessibility"></a>

### Acessibilidade

Paletas categóricas personalizadas exigem codificação visual redundante (traço, símbolo, padrão ou texto); somente o contraste com o fundo não garante acessibilidade para pessoas com alterações na percepção das cores. A adaptação LipariS não é uma paleta oficial de Crameri. Utilize os mesmos papéis das séries em figuras comparáveis. Não utilize códigos hexadecimais específicos de um projeto para séries analíticas.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="application"></a>

### Aplicação analítica

O Bike Sharing utiliza associações explícitas de cores em suas 16 especificações gráficas salvas: EP Muted Pastel (7 gráficos), Nuuk (6), Vik (2: correlação e resíduos) e VikO (1: dia da semana). A paleta padrão de nível superior é EP Muted Pastel; as associações por série gráfica determinam as escalas efetivamente selecionadas. A preparação e a interpretação dos gráficos específicos do projeto pertencem à documentação do Bike Sharing. As associações de cores afetam a apresentação, não os dados ou os cálculos dos modelos.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contato

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Vamos nos conectar e trocar ideias e oportunidades.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->

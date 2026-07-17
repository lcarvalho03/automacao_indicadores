# 📈 Automação de Indicadores de Desempenho de Lojas

**Visão Geral**

Um pipeline de automação completo que calcula indicadores de desempenho diários e anuais para uma rede de lojas com múltiplas unidades, distribuindo automaticamente relatórios personalizados para cada gerente de loja e um ranking consolidado para a diretoria — substituindo o que antes era um processo manual e demorado, feito todos os dias.

**Contexto de Negócio**

Em uma rede de lojas com múltiplas unidades, cada gerente precisa de um resumo rápido do desempenho da sua loja, comparado às metas diárias e anuais. Já a diretoria precisa de uma visão mais ampla — comparando todas as lojas entre si para identificar as melhores e piores performances. Compilar e distribuir manualmente essas informações todas as manhãs não escala bem quando há dezenas de unidades.

**Solução**

Este projeto automatiza todo o fluxo:
- Consolida os dados de vendas de todas as lojas a partir de uma base de dados compartilhada
- Calcula os principais indicadores **por loja**, tanto para o dia mais recente quanto de forma acumulada no ano:
  - Faturamento vs. meta
  - Diversidade de produtos (quantidade de produtos distintos vendidos)
  - Ticket médio por venda
- Gera um resumo personalizado ("OnePage") para cada gerente de loja, enviado diretamente no corpo de um e-mail automático, com indicadores visuais (✅/❌) mostrando se cada meta foi atingida
- Anexa os dados detalhados de vendas de cada loja em um arquivo Excel, apenas no e-mail daquela loja — garantindo que cada gerente veja somente os dados da sua própria unidade
- Envia um e-mail executivo separado para a diretoria, destacando a melhor e a pior loja do dia e do ano, com os rankings completos em anexo
- Arquiva automaticamente o relatório diário de cada loja em uma pasta de backup organizada por data, construindo um histórico ao longo do tempo

**Tecnologias Utilizadas**
- Python 3.x
- pandas — agregação de dados e cálculo de indicadores
- pathlib — organização automática de pastas e arquivos para backup
- openpyxl — geração de relatórios em Excel
- smtplib — envio automático e segmentado de e-mails

**Principais Decisões de Design**
- Seguido o padrão **PEP 8** de estilo de código em todo o projeto
- Aplicados os **princípios SOLID** — separando cálculo de indicadores, geração de relatórios, gerenciamento de arquivos e envio de e-mails em componentes distintos, cada um com responsabilidade única
- Uso do `pathlib` para manipulação seguro e multiplataforma de caminhos de arquivo, em vez de concatenação manual de strings
- Lógica de distribuição de e-mails desenhada para garantir segregação estrita dos dados — cada gerente recebe apenas os dados da sua própria loja

**O que Aprendi**
- Uso prático do pandas para agregações em múltiplos níveis (indicadores diários vs. anuais), agrupados por loja
- Automação de comunicação em massa, personalizada e segmentada, de forma segura
- Estruturação de um pipeline de automação de negócio com múltiplas etapas, aplicando princípios SOLID para manutenibilidade

---

*Desenvolvido como parte dos meus estudos contínuos em automação com Python e desenvolvimento backend.*

## 🛠️ Arquitetura e Boas Práticas

Este projeto foi desenvolvido com foco em manutenibilidade, legibilidade e extensibilidade, aplicando os seguintes princípios de engenharia de software:

### 📐 Princípios SOLID
Buscando uma arquitetura limpa e desacoplada, o projeto foi estruturado respeitando as diretrizes do SOLID, com destaque para:
*   **Princípio da Responsabilidade Única (SRP):** Classes e funções possuem escopos bem definidos e uma única razão para mudar (ex: separação entre as regras de negócio e a persistência de dados).
*   **Princípio do Aberto/Fechado (OCP) & Inversão de Dependência (DIP):** Utilização de classes abstratas (módulo `abc`) e interfaces para permitir que novas funcionalidades sejam adicionadas via extensão, sem a necessidade de modificar o código central existente.

### ♻️ DRY (Don't Repeat Yourself)
*   Centralização de lógicas repetitivas, como tratamento de exceções, conexões com banco de dados e validações, em módulos utilitários compartilhados.
*   Uso de herança, composição e decoradores para reaproveitamento eficiente de código.

### 🐍 Estilo de Código (PEP 8)
Todo o ecossistema do código foi escrito seguindo estritamente as recomendações da **PEP 8**:
*   Nomenclatura padronizada: `snake_case` para funções/variáveis e `PascalCase` para classes.
*   Organização de imports e espaçamentos padronizados para garantir a máxima legibilidade.
*   *(Opcional - remova se não usar)* Código formatado e validado utilizando ferramentas como `Black`, `Flake8` ou `Ruff`.
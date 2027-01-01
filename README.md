<div align="center">

# Dashboard de Abordagens Operacionais

**Abordagens a motoristas reunidas em um painel, para acompanhar por período, instrutor e tipo e apoiar decisões.**

![Looker Studio](https://img.shields.io/badge/Looker_Studio-4285F4?logo=looker&logoColor=white)
![Google Sheets](https://img.shields.io/badge/Google_Sheets-34A853?logo=googlesheets&logoColor=white)
![Google Forms](https://img.shields.io/badge/Google_Forms-7248B9?logo=googleforms&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-blue)

### [Acessar o dashboard](https://datastudio.google.com/reporting/ddc1de6f-2510-4faa-98a6-2b43a5152661)

<a href="https://datastudio.google.com/reporting/ddc1de6f-2510-4faa-98a6-2b43a5152661"><img src="Imagens/dashboard-geral.png" alt="Visão geral do dashboard, com totais, gráficos por instrutor e por tipo de abordagem" width="100%"></a>

</div>

## Sobre o projeto

Ao ingressar na empresa, percebi que os dados operacionais estavam espalhados em várias planilhas e sistemas, o que dificultava transformá-los em informação para decisão. Conversei com a gerência e propus centralizá-los em um painel claro, para gestores e equipe operacional.

> **Dados fictícios:** a base deste repositório foi gerada por script e mantém a estrutura da base real. O projeto é inspirado em um caso real, sem expor informações da empresa ou das pessoas envolvidas.

## Telas

### Visão geral

![Painel completo](Imagens/dashboard-geral.png)

### Filtro por instrutor

![Painel filtrado por instrutor](Imagens/dashboard-por-instrutor.png)

## Funcionalidades

- **Filtros:** período, instrutor e tipo de abordagem.
- **Indicadores:** total de abordagens, motoristas únicos, uso do aplicativo e média por instrutor.
- **Evolução mensal:** abordagens por instrutor nos últimos 12 meses.
- **Reincidência:** lista dos motoristas mais abordados.
- **Adesão ao aplicativo:** quem usa e os motivos de quem não usa.

## O que a análise mostra e o que fazer com isso

Interpretação dos dados fictícios (nov/2025 a out/2026). Os padrões são ilustrativos, o objetivo é mostrar como o painel vira decisão:

- **A reincidência está concentrada em poucos motoristas.** Um deles foi abordado 27 vezes, mais que o dobro do segundo (13). *Ação:* acompanhamento individual desses casos, em vez de repetir a mesma abordagem.
- **Dois tipos de abordagem somam cerca de 55% do total:** "Excesso de velocidade" (29,3%) e "Frenagem brusca" (25,6%). *Ação:* priorizar esses temas nos treinamentos.
- **O maior motivo isolado para não usar o aplicativo é desconhecimento** (64 dos 229 casos sem uso). *Ação:* divulgação e orientação inicial tendem a ter mais efeito do que suporte técnico, que fica para senha (54) e cadastro (22).
- **O instrutor C fez menos abordagens (166) que A e B (265 e 269).** Pode refletir menos dias dedicados a abordagem. *Ação:* antes de comparar desempenho, normalizar as abordagens pelos dias trabalhados.

## Tecnologias

| Tecnologia | Uso no projeto |
| --- | --- |
| Google Forms | Coleta dos registros |
| Google Sheets | Base de dados |
| Looker Studio | Dashboard, filtros e campos calculados |
| Python | Geração de uma base fictícia para reprodução |

## Destaques técnicos

| Desafio | Solução |
| --- | --- |
| Publicar sem expor pessoas ou a empresa | Base inteiramente fictícia, com a estrutura da real |
| Identificar reincidência | Uma linha por abordagem e contagem por motorista |
| Permitir que outra pessoa reproduza | Script em Python com semente fixa, sem bibliotecas externas |
| Deixar os números compreensíveis | Dicionário de dados com colunas e fórmulas dos indicadores |

## Como executar

O painel abre direto pelo [link](https://datastudio.google.com/reporting/ddc1de6f-2510-4faa-98a6-2b43a5152661). Para montar uma cópia:

```bash
git clone https://github.com/caiofreitas-lab/Dashboard-Dados-Operacionais.git
cd Dashboard-Dados-Operacionais
```

1. Importe `Dados/abordagens_ficticias.csv`, a base do painel publicado, em uma planilha do Google Sheets.
2. Conecte a planilha ao Looker Studio e monte os gráficos.

Para gerar outra base com a mesma estrutura (requer Python 3):

```bash
python scripts/gerar_dados_ficticios.py
```

O arquivo sai em `Dados/abordagens_geradas.csv`. Os totais gerais são os mesmos do painel, mas as linhas e os cruzamentos (por instrutor ou por mês) são diferentes.

## Estrutura

```
├── Dados/abordagens_ficticias.csv       base fictícia usada no dashboard
├── Docs/dicionario-de-dados.md          colunas e indicadores
├── Imagens/                             telas do dashboard (PNG e PDF)
└── scripts/gerar_dados_ficticios.py     gera uma base fictícia equivalente
```

## Créditos

- Script de geração dos dados e documentação feitos com apoio de IA (Claude).

## Autor

**Caio Felipe Freitas Silva**

[Portfólio](https://caiofreitas.com.br) · [LinkedIn](https://www.linkedin.com/in/caiofreitas-lab) · [GitHub](https://github.com/caiofreitas-lab)

Distribuído sob a licença [MIT](LICENSE).

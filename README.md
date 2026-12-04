# Ciência de Dados - 2026.2

Repositório individual de atividades, exercícios e laboratórios da disciplina **24T56 - Ciências de Dados (2026.2)**.

## Identificação

- **Discente:** Iury Fredson Germano Miranda
- **Matrícula:** 20240050336
- **Docente:** André Luis Fonseca Faustino
- **Turma:** 24T56

## Roteiros e notebooks

A numeração abaixo segue o site do professor. No Classroom, os números das aulas práticas são diferentes.

| Aula | Tema | Notebook |
| --- | --- | --- |
| 01 | Ferramentas, ambiente e versionamento | [Aula 01](Unidade_01/Aula_01/aula_01_ambiente_versionamento.ipynb) |
| 02 | Introdução aos dados tabulares | [Aula 02](Unidade_01/Aula_02/aula_02_dados_tabulares.ipynb) |
| 03 | Análise de vendas em Python | [Aula 03](Unidade_01/Aula_03/aula_03_analise_vendas_python.ipynb) |
| 04 | Análise de vendas em R | [Aula 04 no Quarto](Unidade_01/Aula_04/aula_04_analise_vendas_r.qmd) |
| 05 | Estatística descritiva | [Aula 05](Unidade_01/Aula_05/aula_05_estatistica_descritiva.ipynb) |
| 06 | Imputação e normalização de dados | [Aula 06](Unidade_02/Aula_06/aula_06_imputacao_normalizacao.ipynb) |
| 07 | Estatística inferencial | [Aula 07](Unidade_02/Aula_07/aula_07_inferencia_estatistica.ipynb) |
| 08 | Testes paramétricos | [Aula 08](Unidade_02/Aula_08/aula_08_testes_parametricos.ipynb) |
| 09 | Testes não paramétricos | [Aula 09](Unidade_02/Aula_09/aula_09_testes_nao_parametricos.ipynb) |
| 10 | Regressão linear | [Aula 10](Unidade_02/Aula_10/aula_10_regressao_linear.ipynb) |
| 11 | Aprendizado não supervisionado | [Aula 11](Unidade_02/Aula_11/aula_11_aprendizado_nao_supervisionado.ipynb) |

As atividades das aulas 01 a 05 foram incluídas no repositório depois das aulas 06 a 11 para completar a sequência dos roteiros.

## Como executar

No diretório do projeto, crie um ambiente com Python 3.12 e instale as dependências.

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

Abra o notebook no editor ou no Jupyter, selecione o Python da `.venv` como kernel e execute todas as células desde o início.

As aulas 02 a 05 usam a base **Online Retail**, de Daqing Chen (2015), licenciada em CC BY 4.0. Baixe o ZIP na [página da base na UCI](https://archive.ics.uci.edu/dataset/352/online+retail), extraia `Online Retail.xlsx` e salve como `data/online_retail.xlsx` na raiz do projeto.

Para a Aula 04, instale R, Quarto e os pacotes indicados abaixo. Renderize a partir da raiz depois de salvar a planilha.

```r
install.packages(c("knitr", "rmarkdown", "dplyr", "ggplot2", "lubridate", "readxl"))
```

```powershell
quarto render Unidade_01/Aula_04/aula_04_analise_vendas_r.qmd
```

As bases das aulas 06 a 11 estão em [`Unidade_02/dados`](Unidade_02/dados/) e vêm do [material oficial da disciplina](https://github.com/oandrefonseca/data-science/tree/main/aulas).

## Outras atividades

- [Desafio do Laboratório #1](Atividades/Desafio_Laboratorio_01/)
- [Atividade 2 - Laboratório Prático](Atividades/Atividade_02_Laboratorio_Pratico/)

O Desafio do Laboratório 1 e a Atividade 2 têm pastas reservadas. As entregas feitas no Classroom ficam separadas dos notebooks de roteiro acima.

## Padrão das entregas

Ao trabalhar em notebooks ou arquivos Quarto:

1. Organizar o código em uma sequência lógica de células executáveis.
2. Incluir a **interpretação textual logo após cada resultado relevante**, como tabelas, medidas estatísticas e gráficos.
3. Explicar o que os valores representam, quais conclusões são justificadas e como respondem à questão.
4. Conferir a execução do notebook e registrar alterações em commits progressivos.

O guia [Como interpretar os resultados](docs/GUIA_DE_INTERPRETACOES.md) descreve a estrutura de escrita, sem respostas das atividades.

## Materiais

- [Acervo da disciplina](https://oandrefonseca.github.io/data-science/)
- [Google Classroom da turma](https://classroom.google.com/c/ODcyMDMyMjE1MDM0)

## Envio

Quando houver exercícios realizados, revisar os conteúdos e enviar **a URL do repositório** no formulário disponibilizado pelo professor no Classroom. Conferir a matrícula e as permissões de acesso antes do envio.

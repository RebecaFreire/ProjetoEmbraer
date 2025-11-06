# Projeto Embraer ✈️

Este projeto tem como objetivo realizar uma análise exploratória de dados relacionados a modelos de aeronaves da Embraer, utilizando Python e bibliotecas como Pandas. A análise inclui métricas como horas de voo, custo de manutenção e taxa de disponibilidade.

## 📁 Estrutura do Projeto

- `pipeline_embraer.py`: Script que conecta ao banco de dados, executa uma query SQL e gera um arquivo CSV com os dados das aeronaves.
- `metrics_aircraft.csv`: Arquivo gerado contendo os dados extraídos.
- `check_csv.py`: Script que realiza a análise exploratória dos dados contidos no CSV.

## 🧪 Tecnologias Utilizadas

- Python 3.10+
- Pandas
- SQLite ou conexão via DBAPI
- Git e GitHub

## 📊 Funcionalidades

- Leitura de dados via SQL
- Geração de arquivo CSV
- Pré-visualização dos dados
- Estatísticas descritivas (média, desvio padrão, quartis)
- Ordenação por custo de manutenção
- Filtro de aeronaves com disponibilidade abaixo de 90%

## 🚀 Como Executar

1. Clone o repositório:
   ```bash
   git clone https://github.com/RebecaFreire/ProjetoEmbraer.git
   cd ProjetoEmbraer

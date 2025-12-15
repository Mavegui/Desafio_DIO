# Desafio DIO - ETL de Notas e Feedbacks

Projeto simples em Python que realiza um pequeno processo ETL (Extract, Transform, Load): lê notas de alunos, associa um feedback baseado na média e gera um arquivo final com o resultado.

💡 Objetivo: demonstrar manipulação de arquivos CSV com pandas e regras de negócio simples para categorização de notas.

---

## Tecnologias / Dependências

- Python 3.8+ (testado com Python 3)
- pandas (conforme `requirements.txt`)

Instale dependências com:

- Instale o ambiente virtual
```bash
python3 -m venv .venv
```

- Habilite o ambiente virtual
```bash
source .venv/bin/activate
```

- Instale as dependências do requirements
```bash
pip install -r requirements.txt
```

---

## Estrutura do projeto

- `etl.py` - script principal que realiza a leitura das planilhas, aplica os feedbacks e grava o arquivo final.
- `notas_alunos.csv` - entrada com as notas e a média dos alunos.
- `feedbacks.csv` - tabela com categorias, faixas de notas e textos de feedback.
- `notas_alunos_finalizado.csv` - saída (gerada pelo script) contendo a coluna `feedback` adicionada.
- `requirements.txt` - dependências do projeto.
- `LICENSE` - licença MIT.

---

## Como funciona

O script `etl.py` realiza os seguintes passos:

1. Lê `notas_alunos.csv` e `feedbacks.csv` usando pandas.
2. Para cada aluno, procura a faixa (`nota_min` <= `media` <= `nota_max`) e retorna o `feedback` correspondente.
3. Escreve o DataFrame resultante em `notas_alunos_finalizado.csv`.

O algoritmo atual usa um loop simples sobre as linhas de `feedbacks.csv` para encontrar a mensagem apropriada.

---

## Uso / Exemplo rápido

1. Garanta que as dependências estejam instaladas (ver seção acima).
2. Rode o script:

### IMPORTANTE: Habilite o ambiente virtual antes de prosseguir!
```bash
python3 etl.py
```

3. Ao final será gerado o arquivo `notas_alunos_finalizado.csv`. Exemplo de execução (saída impressa pelo script):

```
  nome              disciplina nota1 nota2 nota3 media  feedback
0 Guilherme Feitosa Matemática 10    10    10    10.0   Excelente desempenho! Parabéns você tem tendência de ser nerd.
... (demais linhas)
```

---

## Arquivos de exemplo

`notas_alunos.csv` contém colunas: `nome, disciplina, nota1, nota2, nota3, media`.

`feedbacks.csv` contém colunas: `categoria, nota_min, nota_max, feedback` e define as faixas com seus textos.

---

## Licença

Este projeto está licenciado sob a [MIT License](./LICENSE).

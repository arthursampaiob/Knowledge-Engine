# Projeto - Knowledge Engine

## Descrição

Este projeto tem como objetivo a construção de um mecanismo de busca utilizando Lógica de Primeira Ordem. A ideia central é transformar um dataset em uma base de conhecimento lógica, permitindo realizar consultas inteligentes por meio de regras e inferência.

O dataset utilizado contém informações sobre filmes, incluindo orçamento, receita, avaliação, popularidade, duração e idioma.

---

## Dataset

O dataset original foi obtido em formato CSV e contém diversas informações sobre filmes.

Para o projeto, foram selecionadas as seguintes colunas:

* `title` (título do filme)
* `budget` (orçamento)
* `revenue` (receita)
* `vote_average` (nota média)
* `popularity` (popularidade)
* `runtime` (duração)
* `original_language` (idioma)

---

## ETL (Python)

Foi desenvolvido um script em Python responsável por:

- Ler o dataset
- Selecionar colunas relevantes
- Remover valores nulos (`dropna`)
- Remover duplicatas
- Filtrar valores inválidos (budget/revenue negativos)
- Converter tipos numéricos
- Gerar automaticamente a base de conhecimento

### Exemplo de transformação:

CSV:

```csv
Avatar,237000000,2787965087,7.2,150.43,162,en
```

Prolog:

```prolog
filme(avatar, 237000000, 2787965087, 7.2, 150.43, 162.0, en).
```

---

## Base de Conhecimento (Prolog)

A base foi construída com o predicado:

```prolog
filme(Titulo, Budget, Revenue, Nota, Popularidade, Duracao, Idioma).
```

Cada linha do dataset corresponde a um fato na base.

---

## Perguntas (Queries)

Foram desenvolvidas perguntas sofisticadas utilizando regras e inferência lógica.

---

### 1. Qual o filme mais lucrativo?

```prolog
lucro(Filme, Lucro) :-
    filme(Filme, Budget, Revenue, _, _, _, _),
    Lucro is Revenue - Budget.

filme_mais_lucrativo(Filme, Lucro) :-
    setof(L-F, lucro(F, L), Lista),
    reverse(Lista, [Lucro-Filme | _]).
```

---

### 2. Ranking dos filmes por nota

```prolog
top_filmes_por_nota(Lista) :-
    findall(Nota-Filme, filme(Filme, _, _, Nota, _, _, _), L),
    sort(L, Ordenado),
    reverse(Ordenado, Lista).
```

---

### 3. Média de notas por idioma

```prolog
media_notas_idioma(Idioma, Media) :-
    setof(Idioma, F^B^R^N^P^D^filme(F, B, R, N, P, D, Idioma), Idiomas),
    member(Idioma, Idiomas),
    findall(Nota, filme(_, _, _, Nota, _, _, Idioma), Notas),
    length(Notas, N),
    N > 0,
    sum_list(Notas, Soma),
    Media is Soma / N.
```

---

## Como executar

1. Executar o script Python:

```bash
python main.py
```

2. Abrir o arquivo `filmes.pl` no Prolog: https://swish.swi-prolog.org/

3. Colar a base na área **Program**

4. Executar queries na área **Query**

---

## Aluno: 

*Arthur Sampaio Bernardes*

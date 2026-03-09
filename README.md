# Desafio SQL e Docker - Solução

## Visão Geral

Este desafio exigiu a criação de um banco de dados MySQL em contêiner e a escrita de um script para consultar informações do produto por ID.

## Arquivos incluídos

 - **docker-compose.yaml**: Configuração do Docker para o contêiner do MySQL.
 -  **init.sql**: Schema do banco de dados e dados fictícios inseridos - id, nome e preço.
 - **get_product.py**: Arquivo com a função em Python que recebe um id como parâmetro e retorna os dados do produto em Json.

## Solução

Para resolver o desafio, foi desenvolvido um pequeno script em Python que consulta um produto no banco de dados e retorna o resultado em formato JSON.

### 1. Inicialização do ambiente

Primeiramente, o banco de dados é executado utilizando **Docker Compose**, que permite subir rapidamente o container com **MySQL** já configurado.

Isso garante um ambiente isolado e reproduzível para execução do projeto.

----------

### 2. Conexão com o banco de dados

A aplicação foi desenvolvida em **Python** utilizando a biblioteca **mysql.connector** para realizar a conexão com o banco de dados.

Essa biblioteca permite executar consultas SQL e recuperar os resultados diretamente na aplicação.

----------

### 3. Consulta ao banco de dados

Foi implementada uma função simples chamada `get_product_by_id`, responsável por:

-   Receber o **ID do produto** como parâmetro
    
-   Executar uma consulta SQL utilizando **query parametrizada**
    
-   Retornar o resultado encontrado
    

----------

### 4. Conversão dos dados para JSON

O resultado retornado pelo banco é convertido para **JSON** utilizando a biblioteca `json` do Python.

Isso permite que os dados sejam exibidos em um formato estruturado e facilmente consumido por APIs ou outras aplicações.

Também foi realizada a conversão de valores do tipo **Decimal** para **float**, garantindo compatibilidade com a serialização em JSON.

----------

### 5. Tratamento de exceções

Foi utilizado um bloco `try/except` para capturar possíveis erros relacionados à conexão ou execução de consultas no banco de dados.

Isso evita que a aplicação seja interrompida inesperadamente e permite retornar mensagens de erro de forma controlada.

----------

### 6. Boas práticas aplicadas

Durante o desenvolvimento foram adotadas algumas boas práticas, como:

-   Uso de **queries parametrizadas** para maior segurança
    
-   **Tratamento de exceções** para maior robustez da aplicação
    
-   **Fechamento correto da conexão e do cursor** após o uso
    
-   Organização do código em **funções reutilizáveis**
    
-   Utilização de **JSON formatado** para melhor leitura dos resultados

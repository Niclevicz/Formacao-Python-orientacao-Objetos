# 🚀 Formação Python com Orientação a Objetos - Projeto Sabor Express

Bem-vindo(a) ao meu repositório da formação "Aprenda a programar em Python com Orientação a Objeto" da Alura! Este espaço documenta a construção da aplicação "Sabor Express", um app de gerenciamento de restaurantes desenvolvido ao longo dos cursos.
O foco aqui é a aplicação prática dos fundamentos de Python e dos pilares da Orientação a Objetos (POO) em um projeto único e coeso.

## 📂 Estrutura do Projeto

Este repositório está organizado nas seguintes pastas principais, cada uma correspondendo a um módulo da formação:

1. **`1.Python_crie_sua_primeira_aplicacao`**: Contém os scripts do primeiro curso "Python: crie a sua primeira aplicação", focado nos fundamentos do Python, funções, listas e dicionários 
2. **`2.Aplicando_Orientacao_Objeto`**: Contém o código-fonte principal do projeto "Sabor Express", onde aplicamos os conceitos dos cursos "Python: aplicando a Orientação a Objetos" e "Python: avance na Orientação a Objetos e consuma API". Aqui estão as classes, herança, polimorfismo e a criação da API com FastAPI.

## 🛠️ Tecnologias Utilizadas

Neste projeto, as principais tecnologias e ferramentas utilizadas foram:

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)

* **Python:** Linguagem principal para toda a lógica do projeto, incluindo a aplicação dos conceitos de Orientação a Objetos.
* **FastAPI:** Framework web utilizado para construir os endpoints da API do "Sabor Express".
* **Requests:** Biblioteca usada para consumir a API externa de restaurantes.
* **Uvicorn:** Servidor ASGI utilizado para executar a aplicação FastAPI.

## ☕ Como Usar/Executar o Projeto

Este projeto contém duas aplicações principais que são executadas de formas diferentes: um aplicativo de console (Curso 1) e uma API web (Curso 2 e 3).

### 1. Configuração Inicial (Obrigatória)

Antes de executar qualquer aplicação, você precisa configurar o ambiente:

1.  **Clone o Repositório:**
    ```bash
    git clone https://github.com/Niclevicz/Formacao-Python-orientacao-Objetos.git
    cd Formacao-Python-orientacao-Objetos
    ```

2.  **Crie e Ative o Ambiente Virtual:**
    É uma boa prática criar um ambiente virtual (venv) para isolar as dependências do projeto.
    ```bash
    # Criar o ambiente
    python -m venv venv
    
    # Ativar no Windows
    .\venv\Scripts\activate
    
    # Ativar no macOS/Linux
    source venv/bin/activate
    ```

3.  **Instale as Dependências:**
    As bibliotecas necessárias, como `fastapi` e `requests`, estão listadas no arquivo `requirements.txt`.
    ```bash
    pip install -r requirements.txt
    ```

---
### 2. Executando a Aplicação 1 (Sabor Express - Console)

Esta é a primeira aplicação desenvolvida, que roda diretamente no seu terminal.

1.  Navegue até a pasta do primeiro curso:
    ```bash
    cd 1.Python_crie_sua_primeira_aplicacao
    ```

2.  Execute o script principal:
    ```bash
    python modulos_e_funçoes.py
    ```
3.  O menu interativo do "Sabor Express" aparecerá no seu terminal.

---
### 3. Executando a Aplicação 2 (Sabor Express - API)

Esta é a API web construída com FastAPI.

1.  Navegue até a pasta do segundo curso (se você já estava na pasta 1, volte com `cd ..`):
    ```bash
    cd 2.Aplicando_Orientacao_Objeto
    ```

2.  Inicie o servidor web com `uvicorn`:
    ```bash
    uvicorn main:app --reload
    ```
    * `main` se refere ao arquivo `main.py`.
    * `app` se refere ao objeto `app = FastAPI()` dentro do arquivo.
    * `--reload` faz o servidor reiniciar automaticamente se você alterar o código.

3.  **Acesse a API:**
    Abra seu navegador e acesse [http://127.0.0.1:8000](http://127.0.0.1:8000). Você verá a mensagem `{"Hello":"World"}`.

4.  **Visualize a Documentação (Swagger):**
    O FastAPI cria uma documentação interativa automaticamente. Acesse:
    [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## 📖 Conteúdo Detalhado

Abaixo, um detalhamento do conteúdo abordado em cada parte da formação, com links para as respectivas pastas:

1.  **[Python: crie a sua primeira aplicação](./1.Python_crie_sua_primeira_aplicacao/)**:
    * Aprendizado dos fundamentos da linguagem Python.
    * Criação da primeira aplicação interativa de console ("Sabor Express").
    * Manipulação de listas, dicionários, funções e módulos.

2.  **[Aplicando e Avançando na Orientação a Objetos](./2.Aplicando_Orientacao_Objeto/)**:
    * Evolução do projeto "Sabor Express" aplicando os pilares da Orientação a Objetos (Classes, Objetos, Métodos).
    * Consumo de APIs externas com a biblioteca `requests`.
    * Criação de uma API web para o "Sabor Express" utilizando o framework FastAPI.

***Clique nos links acima para explorar os arquivos de cada módulo.***

## 🎓 Certificações

Os certificados de conclusão de cada curso desta formação (em formato `.png`) podem ser encontrados dentro das respectivas pastas de curso neste repositório, documentando a conclusão e o aprendizado adquirido em cada etapa.

## 📝 Licença

O conteúdo deste repositório está licenciado sob a [Licença MIT](LICENSE).

Sinta-se à vontade para explorar o código para fins de aprendizado, mas lembre-se de dar o devido crédito se utilizá-lo como base para seus próprios projetos.
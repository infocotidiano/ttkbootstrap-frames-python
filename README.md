# Tela Frame com ttkbootstrap

Projeto de exemplo em Python usando `ttkbootstrap` para criar uma interface gráfica com múltiplas telas (Home, Cliente e Produto).

## Sobre

Este projeto demonstra uma aplicação simples de desktop com `tkinter` aprimorado por `ttkbootstrap`. A janela principal possui um menu lateral para navegar entre as telas de cadastro de clientes e produtos.

## Funcionalidades

- Tela inicial com título
- Tela de cadastro de clientes
- Tela de cadastro de produtos
- Navegação entre telas via menu lateral
- Tema `flatly` aplicado com `ttkbootstrap`

## Requisitos

- Python 3.8 ou superior
- `ttkbootstrap==1.6.1`

## Instalação

1. Clone o repositório ou copie os arquivos para sua máquina.
2. Crie um ambiente virtual (recomendado):

```bash
python -m venv venv
```

3. Ative o ambiente virtual:

- Windows PowerShell:
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
- Windows CMD:
  ```cmd
  .\venv\Scripts\activate.bat
  ```

4. Instale as dependências:

```bash
pip install -r requirements.txt
```

## Execução

Execute o arquivo principal:

```bash
python main.py
```

## Estrutura do projeto

```
Tela_frame_ttkbootstrap/
│
├── controller/
│   └── app_controller.py
│
├── views/
│   ├── home_view.py
│   ├── home_cliente.py
│   └── home_produto.py
│
├── main.py
└── requirements.txt
```

- `main.py` - ponto de entrada da aplicação
- `requirements.txt` - dependências do projeto
- `controller/app_controller.py` - classe principal da aplicação e gerenciamento de telas
- `views/home_view.py` - tela inicial
- `views/home_cliente.py` - tela de cadastro de clientes
- `views/home_produto.py` - tela de cadastro de produtos

## Observações

- Este projeto é um exemplo básico e não possui persistência de dados.
- O objetivo é demonstrar a arquitetura de telas e navegação usando `ttkbootstrap`.

# Link do video youtube:  
[![Nome do Vídeo](https://img.youtube.com/vi/-zPSlHz-lXM/0.jpg)](https://www.youtube.com/watch?v=-zPSlHz-lXM)

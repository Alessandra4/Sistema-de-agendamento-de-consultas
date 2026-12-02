# Agenda Clínica — Sistema de Agendamento de Consultas

## 1. Sobre o projeto

O Agenda Clínica é um sistema desenvolvido em Python para auxiliar no gerenciamento de consultas médicas. O projeto foi elaborado para a disciplina de Algoritmos, com o objetivo de aplicar os conceitos de programação por meio de um sistema de cadastro e gerenciamento de agendamentos.

## 2. Objetivo

Facilitar o controle de consultas, permitindo cadastrar pacientes, visualizar agendamentos, pesquisar informações, atualizar dados e realizar cancelamentos ou exclusões.

## 3. Tecnologias utilizadas

- Python
- JSON para armazenamento dos dados
- Biblioteca `json` para leitura e gravação dos registros
- Biblioteca `datetime` para validação de datas e horários

## 4. Funcionalidades

O sistema possui as seguintes operações:

- **Cadastrar consulta:** registra paciente, telefone, médico, especialidade, data e horário.
- **Listar consultas:** apresenta as consultas cadastradas.
- **Buscar consulta:** permite pesquisar pelo ID ou nome do paciente.
- **Atualizar consulta:** possibilita modificar os dados de um agendamento.
- **Cancelar consulta:** altera o status da consulta para cancelada.
- **Excluir consulta:** remove um registro mediante confirmação.

## 5. Validações

O sistema realiza verificações para evitar informações incorretas, incluindo:

- Campos obrigatórios.
- Formato do telefone.
- Formato da data e do horário.
- Impedimento de agendamentos em datas passadas.
- Verificação de conflito de horário para o mesmo médico.

## 6. Armazenamento dos dados

Os dados são armazenados no arquivo `banco_dados.json`, utilizando o formato JSON.

Dessa forma, as consultas cadastradas permanecem salvas mesmo depois que o programa é encerrado. Ao iniciar novamente, o sistema carrega os registros armazenados no arquivo.

## 7. Como executar

1. Instale o Python em seu computador.
2. Baixe ou clone este repositório.
3. Mantenha os arquivos `main.py` e `banco_dados.json` na mesma pasta.
4. Abra o terminal na pasta do projeto.
5. Execute o comando:

```bash
python main.py
```

## 8. Considerações finais

O desenvolvimento deste projeto permitiu aplicar conceitos de algoritmos e programação em Python, especialmente o uso de funções, listas, dicionários, estruturas condicionais, repetições, validações e manipulação de arquivos.

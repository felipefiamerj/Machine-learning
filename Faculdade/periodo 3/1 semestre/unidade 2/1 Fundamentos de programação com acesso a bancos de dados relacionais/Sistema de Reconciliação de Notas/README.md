🚀 Projeto de Reconciliação e Persistência de Dados (InovaRH)
Este projeto simula a modernização de um sistema legado de processamento de notas fiscais, migrando rotinas que anteriormente rodavam em stored procedures (Oracle/Mainframe) para uma aplicação Python moderna, segura e agnóstica a banco de dados.

🧠 Conceitos Aplicados (Baseados em Engenharia de Software)
Abstração de Banco de Dados: Uso de SQLAlchemy para garantir que a aplicação funcione em qualquer SGBD (Oracle, PostgreSQL, SQLite), eliminando o acoplamento excessivo.

Data Cleaning (Reconciliação): Implementação de rotina para tratamento de registros duplicados, correção de tipos e filtragem de integridade de dados via Pandas.

Segurança da Informação: Migração de processamento do lado do servidor (Stored Procedures) para aplicação externa, seguindo protocolos modernos de compliance.

Padrão DAO (Data Access Object): Separação clara entre lógica de negócio e persistência.

🛠️ Tecnologias
Python 3.x

Pandas (Processamento de dados)

SQLAlchemy (ORM e Conectividade)

SQLite (Desenvolvimento e Teste)
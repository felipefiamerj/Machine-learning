// qual banco de dados usar ?
use aula6_DB
// Preparação das tabelas do banco de dados
// criação da tabela dapatamento
departamentocreate table departamento (
id int not null auto_increment primary key,
nome varchar (40)
);
// criação da tabela funcionario
create table funcionario (
id int not null auto_increment primary key,
nome varchar (40),
matricula int,
salario float,
comissao float,
uf varchar(2),
iddepto int not null
);
//criação do relacionamento entre Departamento e Funcionario = FK = chave estrangeira
ALTER TABLE funcionario ADD FOREIGN KEY (iddepto) REFERENCES departamento (id);
//mostra todos os dados de cada uma das tabelas
select * from funcionario;
select * from departamento;
//insere de dados nas tabelas
// tabela de departamento
INSERT INTO departamento (id,nome) VALUES (1,"Pessoal");
INSERT INTO departamento (id,nome) VALUES (2,"Financeiro");
INSERT INTO departamento (id,nome) VALUES (3, "Atendimento ao cliente");
INSERT INTO departamento (id,nome) VALUES (4, "Ouvidoria");
//tabela de funcionarios, atentando a FK
INSERT INTO funcionario VALUES (1,"Jose Carlos da Costa Lima",1,12000.00,200.00,"RJ",1);
INSERT INTO funcionario VALUES (2,"Luca Vilasboas",1,10000.00,100.00,"RJ",1);
INSERT INTO funcionario VALUES (3,"Amanda Lira",1,8000.00,100.00,"SP",1);
INSERT INTO funcionario VALUES (4,"Jorge Vidal",1,8000.00,100.00,"RS",1);
INSERT INTO funcionario VALUES (5,"Maria Clara Guedes",5,200.00,50.00,"RJ",2);
INSERT INTO funcionario VALUES (6,"Leo Buscaglia",6,10000.00,100.00,"SP",2);
INSERT INTO funcionario VALUES (7,"Marcelo Rubens Paes",7,8000.00,100.00,"SP",2);
INSERT INTO funcionario VALUES (8,"Felipe Fiame",8,3500.00,95.00,"RJ",3);
INSERT INTO funcionario VALUES (9,"Marcos Ribello",9,1500.00,30.00,"RJ",3);
INSERT INTO funcionario VALUES (10,"Jorge lucas",9,7500.00,150.00,"RJ",4);

// Alterando dados =  campo matricula do 2° ao 4° registro de funcionario
UPDATE funcionario set matricula = id where id in (2,3,4,10)
select * from funcionario where iddepto=1

// mostrar todos os dados dos funcionarios lotados no iddpto=1 E da UF RJ 
select * from funcionario where iddepto=1 and uf="RJ"

//mostrar nome e matricula dos funcionarios do iddepto=1 OU do Iddepto=2
select * from funcionario where iddepto=1 OR iddepto=2

// mostrar o nome dos funcionarios com salario maior que 5mil e comissao maior ou igual 100
select nome from funcionario where salario> 5000 and comissao >=100

// Mostrar nome e matricula dos funcionario com salario >=40,00 e salario <=2000 - usar com between
select nome,matricula from funcionario where salario>=40 and salario<=2000
select nome,matricula from funcionario where salario between 40 and 2000

//Mostrar os diferentes departamentos com funcionarios alocados - distinct


// mostrar quantos funcionarios tem no departamento de codigo 2
select count(*) from funcionario where iddepto=2

// mostra valor total e a media dos salarios de todos os funcionarios 
select avg (salario) from funcionario 

// mostra valor total e a media dos salarios de todos os funcionarios do departamento de codigo 1
select avg(salario) from funcionario where iddepto=1

//mostrar o total e a media dos salarios, agrupados por departamento
select iddepto,avg (salario) from funcionario group by iddepto 

//mostrar nme do funcionario e nome do departamento de cada funcionario cadastrado
select f.nome,d.nome from funcionario as f , departamento as d where f.iddepto = d.id

// mesma solucao com JOIN
select f.nome,d.nome from funcionario as f join departamento as d where f.iddepto = d.id
// mostrar os funcioraios dos departamentos de codigos 2 e 3 ordenados pelo nome do funcionario - order by
select * from funcionario order by salario asc

//apagar todos os fucionarios
delete from funcionario
//apagar todos os departamentos
delete from departamento
// apagar a tabela de funcionario 







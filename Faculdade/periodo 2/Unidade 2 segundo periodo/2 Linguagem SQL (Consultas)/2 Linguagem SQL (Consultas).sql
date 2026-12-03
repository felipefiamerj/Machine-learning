// qual banco usar
use aula7_db


//preparando das tabelas do banco de dados
// criação da tabela dependentes
create table dependentes (
id int not null auto_increment primary key,
nome varchar(40)
);


//criação da tabela contatos
create table contatos (
id int not null auto_increment primary key,
nome varchar(40),
celular varchar(15),
telefone varchar(15),
cidade varchar(40),
uf varchar(2),
media float,
iddepto int not null
);

select * from contatos;
select * from dependentes;
// tabela de dependentes

// tabela de contatos, atentando a FK
INSERT INTO contatos VALUES(1,"Adriana Silverio",21999873344,2122686390,"rio de janeiro","RJ",9.2,1);
INSERT INTO contatos VALUES(2,"Beatriz Silveira",11998764521,1133856021,"osasco","SP",7.8,2);
INSERT INTO contatos VALUES(3,"Carlos Teixeira",11998731110,1122560933,"são paulo","SP",3.3,3);
INSERT INTO contatos VALUES(4,"Marcio Pereira",21987658877,2138583322,"rio de janeiro","RJ",6.8,4);
INSERT INTO contatos VALUES(5,"Iranildo Tavarez",22992920222,2234673044,"petropolis","RJ",8.5,5);
INSERT INTO contatos VALUES(6,"Tereza cristina",11987622222,1136752233,"são paulo","SP",9.2,6);


select * from contatos
select * from contatos where UF= "RJ" or UF="SP"
SELECT * FROM contatos where cidade = "rio de janeiro"
select * from contatos where media >=8.2
select * from contatos where nome < "carlos"
select * from contatos where media >=6 and media <=6.9

select UF, AVG(media) as media
from contatos 
group by UF

select count(*)
from contatos
where UF="RJ"


select min(media) from contatos
select sum(media) from contatos

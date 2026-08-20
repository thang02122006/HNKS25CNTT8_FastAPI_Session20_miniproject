create database ss20_kt;
use ss20_kt;

create table classrooms(
	id INT primary key auto_increment,
    class_code VARCHAR(20) not null unique,
    class_name VARCHAR(100) not null
);
create table students(
	id INT primary key auto_increment,
    student_code VARCHAR(20) not null unique,
    full_name VARCHAR(100) not null,
    email VARCHAR(100) not null,
    class_id INT,
    foreign key (class_id) references classrooms(id)
)

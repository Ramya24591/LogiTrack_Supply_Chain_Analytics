use logitrack;
-- 1. WAREHOUSE
create table warehouse( 
warehouse_id int primary key,
 name varchar(30), 
 city varchar(30), 
 state varchar(40),
 capacity int);
 
 -- 2. DRIVER
 CREATE TABLE driver(
 driver_id int primary key,
 name varchar(50),
 experience int,
 rating int,
 join_date date);
 
 alter table driver modify column rating decimal (3,2);
 
 -- 3. Vehicle
 create table vehicle (
 vehicle_id int primary key,
 vehicle_type varchar(50),
 capacity_kg int,
 fuel_type varchar(30),
 status varchar(40)
 );
 
 -- 4. Route
 create table route(
 route_id int primary key,
 origin_city varchar(50),
 dest_city varchar(50),
 distance_km int,
 route_type varchar(50)
 );
 
 
 -- 5. Shipping
 create table shipping (
 shipment_id int primary key,
warehouse_id int,
driver_id int,
vehicle_id int,
route_id int,
shipment_dt datetime,
weight_kg decimal(10,2),
priority varchar(50),

foreign key (warehouse_id) references warehouse (warehouse_id),
foreign key (driver_id) references driver (driver_id),
foreign key (vehicle_id) references vehicle (vehicle_id),
foreign key (route_id) references route (route_id));
 
 -- 6. Deliveries
 create table delivery(
 delivery_id int primary key,
shipment_id int unique,
actual_dt datetime,
status varchar(30),
delay_hours decimal(10,2),

foreign key (shipment_id) references shipping (shipment_id));

-- 7. Feedback
create table feedback(
feedback_id int primary key,
delivery_id int unique,
rating int,
comment varchar(200),
feedback_dt datetime,

foreign key (delivery_id) references delivery (delivery_id));
 
 show tables;
 describe warehouse;
 describe vehicle;
 describe driver;
 describe route;
 describe shipping;
 describe delivery;
 describe feedback;
 
 SHOW CREATE TABLE shipping;
 
SELECT
    TABLE_NAME,
    COLUMN_NAME,
    CONSTRAINT_NAME,
    REFERENCED_TABLE_NAME,
    REFERENCED_COLUMN_NAME
FROM information_schema.KEY_COLUMN_USAGE
WHERE TABLE_SCHEMA = 'logitrack'
AND REFERENCED_TABLE_NAME IS NOT NULL;

-- CHECK THE DATA LOADED
select*from warehouse;
select count(*) as `Total warehouse` from warehouse;
 
select*from driver;
select count(*) as `Total driver` from driver;

select*from vehicle;
select count(*) as `Total vehicle` from vehicle;

select*from route;
select count(*) as `Total route` from route;

select*from shipping;
select count(*) as `Total shipping` from shipping;

select*from delivery;
select count(*) as `Total delivery` from delivery;

select*from feedback;
select count(*) as `Total feedback` from feedback;



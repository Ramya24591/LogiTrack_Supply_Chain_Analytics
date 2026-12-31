USE logitrack;
show tables;
describe shipping;
describe delivery;
-- =====================================================
 # Q1 – OVERALL DELIVERY PERFORMANCE
-- =====================================================
SELECT 
    COUNT(s.shipment_id) AS `Total Shipment`,
    COUNT(d.delivery_id) AS `Total Delivery`,
    SUM(CASE
        WHEN d.status = 'Delivered' THEN 1
        ELSE 0
    END) AS `Delivered Shipments`,
    SUM(CASE
        WHEN d.status = 'Delayed' THEN 1
        ELSE 0
    END) AS `Delayed Shipments`,
    SUM(CASE
        WHEN d.status = 'Cancelled' THEN 1
        ELSE 0
    END) AS `Cancelled Shipments`,
    SUM(CASE
        WHEN d.status = 'In-Transit' THEN 1
        ELSE 0
    END) AS `In-Transit Shipments`,
    ROUND(SUM(CASE
                WHEN d.status = 'Delivered' THEN 1
                ELSE 0
            END) * 100.0 / NULLIF(COUNT(s.shipment_id), 0),
            2) AS `Percentage of Delivered Shipments (%)`,
    ROUND(AVG(CASE
                WHEN d.status = 'Delayed' THEN d.delay_hours
            END),
            2) AS `Average Delayed Hours`
FROM
    shipping AS s
        LEFT JOIN
    delivery AS d ON s.shipment_id = d.shipment_id;
    
-- =====================================================
 # Q2 – AVERAGE DELAY BY ROUTE TYPE
-- =====================================================
SELECT 
    r.route_type,
    COUNT(s.shipment_id) AS Total Shipments,
    ROUND(AVG(d.delay_hours), 2) AS Average delay hours
FROM
    shipping AS s
        INNER JOIN
    delivery AS d ON s.shipment_id = d.shipment_id
        INNER JOIN
    route AS r ON s.route_id = r.route_id
WHERE
    d.status = 'Delayed'
GROUP BY r.route_type
ORDER BY 'Average Delay Hours' DESC

-- =====================================================
 # Q3 – TOP PERFORMING DRIVERS
-- =====================================================
SELECT 
    dr.driver_id AS `Driver ID`,
    dr.name AS `Driver name`,
    dr.experience AS `Driver Experience`,
    dr.rating AS `Driver Rating`,
    COUNT(DISTINCT s.shipment_id) AS `Total Shipments`,
    SUM(CASE
        WHEN d.status = 'Delivered' THEN 1
        ELSE 0
    END) AS `Delivered Shipments`,
    SUM(CASE
        WHEN d.status = 'Delayed' THEN 1
        ELSE 0
    END) AS `Delayed Shipments`
FROM
    driver AS dr
        INNER JOIN
    shipping AS s ON dr.driver_id = s.driver_id
        INNER JOIN
    delivery AS d ON s.shipment_id = d.shipment_id
GROUP BY dr.driver_id , dr.name , dr.experience , dr.rating
ORDER BY dr.rating DESC , `Delivered Shipments` DESC
LIMIT 10;

-- =====================================================
 # Q4 – DELIVERY PERFORMANCE BY WAREHOUSE
-- =====================================================
SELECT 
    w.warehouse_id AS `WH ID`,
    w.name AS `WH Name`,
    w.city AS `WH City`,
    w.state AS `WH state`,
    COUNT(DISTINCT s.shipment_id) AS `Total Shipment`,
    SUM(CASE
        WHEN d.status = 'Delivered' THEN 1
        ELSE 0
    END) AS `Delivered Shipments`,
    SUM(CASE
        WHEN d.status = 'Delayed' THEN 1
        ELSE 0
    END) AS `Delayed Shipments`,
    ROUND(SUM((CASE
                WHEN d.status = 'Delivered' THEN 1
                ELSE 0
            END) * 100.0) / NULLIF(COUNT(DISTINCT s.shipment_id), 0),
            2) AS `Success Rate of Delivery (%)`
FROM
    warehouse AS w
        INNER JOIN
    shipping AS s ON w.warehouse_id = s.warehouse_id
        INNER JOIN
    delivery AS d ON s.shipment_id = d.shipment_id
GROUP BY w.warehouse_id , w.name , w.city , w.state
ORDER BY `Success Rate of Delivery (%)` DESC

-- =====================================================
 # Q5 – MONTHLY DELIVERY TRENDS
-- =====================================================
SELECT 
    YEAR(d.actual_dt) AS `Delivery Year`,
    MONTH(d.actual_dt) AS `Delivery MONTH`,
    MONTHNAME(d.actual_dt) AS `Delivery MONTH NAME`,
    COUNT(d.delivery_id) AS `Total Shipment`,
    SUM(CASE
        WHEN d.status = 'Delivered' THEN 1
        ELSE 0
    END) AS `Delivered Shipments`,
    SUM(CASE
        WHEN d.status = 'Delayed' THEN 1
        ELSE 0
    END) AS `Delayed Shipments`,
    ROUND(SUM((CASE
                WHEN d.status = 'Delivered' THEN 1
                ELSE 0
            END) * 100.0) / NULLIF(COUNT(DISTINCT d.delivery_id), 0),
            2) AS `Success Rate of Delivery (%)`
FROM
    delivery AS d
WHERE
    d.delay_hours <= 10
GROUP BY YEAR(actual_dt) , MONTH(actual_dt) , MONTHNAME(actual_dt)
ORDER BY `Delivery year` ASC , `Delivery month` ASC;
-- =====================================================
 # Q6 – VEHICLE UTILISATION
-- =====================================================
SELECT 
    v.vehicle_id,
    v.vehicle_type,
    v.capacity_kg,
    v.fuel_type,
    v.status AS vehicle_status,
    COUNT(s.shipment_id) AS total_shipments,
    COALESCE(SUM(s.weight_kg), 0) AS total_shipment_weight_kg,
    ROUND(AVG(s.weight_kg), 2) AS average_shipment_weight_kg,
    ROUND(AVG(s.weight_kg) * 100.0 / NULLIF(v.capacity_kg, 0),
            2) AS capacity_utilization_percentage
FROM
    vehicle AS v
        LEFT JOIN
    shipping AS s ON v.vehicle_id = s.vehicle_id
GROUP BY v.vehicle_id , v.vehicle_type , v.capacity_kg , v.fuel_type , v.status
ORDER BY total_shipments DESC;

-- =====================================================
 # Q7- CUSTOMER RATING BY DELIVERY STATUS
-- =====================================================
SELECT 
    d.status AS `Delivery Status`,
    COUNT(d.shipment_id) AS `Total Shipments`,
    MIN(f.rating) AS `Minimum Rating`,
    MAX(f.rating) AS `Maximum Rating`,
    ROUND(AVG(f.rating), 2) AS `Average Rating`
FROM
    delivery AS d
        LEFT JOIN
    feedback AS f ON d.delivery_id = f.delivery_id
GROUP BY d.status
ORDER BY `Average Rating` DESC;


-- =====================================================
 # Q8 – DELAY ANALYSIS BY DISTANCE CATEGORY
-- =====================================================
with delivery_analysis as
(select 
r.distance_km as `Route Ditance(km)`,
r.route_type as `Route Type`,
s.shipment_id as `Shipment ID`,
d.status AS `Delivery Status`,
d.delay_hours as `Delivery Hours`,
case 
when r.distance_km <=683 then 'Short'
when r.distance_km <=1116 then 'Medium'
when r.distance_km <=1683 then 'Long'
else 'Very Long'
end as `Distance Category`
from route as r
inner join shipping as s on r.route_id=s.route_id
inner join delivery as d on s.shipment_id=d.shipment_id
)
select 
`Distance Category`,
count(`Shipment ID`) as `Total Shipments`,
sum(case 
when `Delivery Status` = 'Delayed' then 1 else 0 end) as `Delayed Shipments`,
round(avg(`Delivery Hours`),2) as `Avg Delay Hours`,
(sum(case 
when `Delivery Status` = 'Delayed' then 1 else 0 end)*100/count(`Shipment ID`))
 as `% of Delayed Shipments`
from delivery_analysis
group by `Distance Category`
order by `% of Delayed Shipments` desc;


-- =====================================================
 # Q9 – DRIVER PERFORMANCE BY EXPERIENCE LEVEL
-- =====================================================
with driver_analysis as
(
select
dr.driver_id as `Driver ID`,
dr.experience AS `Driver Experience`,
dr.rating as `Driver Rating`,
s.shipment_id as `Shipment ID`,
d.status as `Delivery Status`,
d.delay_hours as `Delay Hours`,
case 
when dr.experience <=5 then 'Junior Level (1-5 Yrs)'
when dr.experience <=10 then 'Mid Level (6-10 Yrs)'
when dr.experience <=15 then 'Senior Level (11-15 Yrs)'
else 'Expert (> 15 Yrs)'
end as `Experience Category`
from driver as dr
left join shipping as s on s.driver_id = dr.driver_id
left join delivery as d ON s.shipment_id=d.shipment_id
)

SELECT
`Experience Category`,
count(`Shipment ID`) as `Toptal Shipments`,
round(avg(`Driver Rating`),2) as `Average Driver Rating`,
round(avg(`Delay Hours`),2) as `Average Delay Hours`,
sum(
case
when `Delivery Status`= 'Delivered' THEN 1 
ELSE 0 
END) AS `Delivered Status of Driver`
from driver_analysis
where `Driver Rating`>0
group by `Experience Category`
order by `Experience Category`;


-- =====================================================
 # Q10 – DAY OF WEEK ANALYSIS
-- =====================================================
SELECT 
    DAYNAME(d.actual_dt) AS `Delivery Day`,
    COUNT(d.delivery_id) AS `Total Shipments`,
    SUM(CASE
        WHEN d.status = 'Delivered' THEN 1
        ELSE 0
    END) AS `Delivered Shipments`,
    SUM(CASE
        WHEN d.status = 'Delayed' THEN 1
        ELSE 0
    END) AS `Delayed Shipments`,
    ROUND(AVG(d.delay_hours), 2) AS `Average Delay Hours`,
    ROUND(SUM(CASE
                WHEN d.status = 'Delivered' THEN 1
                ELSE 0
            END) * 100.0 / COUNT(d.delivery_id),
            2) AS `Delivery Success Rate (%)`
FROM
    delivery AS d
WHERE
    d.actual_dt IS NOT NULL
GROUP BY DAYNAME(d.actual_dt)
ORDER BY MIN(WEEKDAY(d.actual_dt));

# ADDITIONAL QUESTIONS 
-- =====================================================
 # Q11: DELIVERY PERFORMANCE BY SHIPMENT PRIORITY
-- =====================================================
SELECT 
    s.priority AS `Shipment Priority`,
    COUNT(s.shipment_id) AS `Total Shipments`,
    SUM(CASE
        WHEN d.status = 'Delivered' THEN 1
        ELSE 0
    END) AS `Delivered Shipments`,
    SUM(CASE
        WHEN d.status = 'Delayed' THEN 1
        ELSE 0
    END) AS `Delayed Shipments`,
    ROUND(AVG(d.delay_hours), 2) AS `Average Delay Hours`,
    ROUND(SUM(CASE
                WHEN d.status = 'Delivered' THEN 1
                ELSE 0
            END) * 100.0 / COUNT(s.shipment_id),
            2) AS `Delivery Success Rate (%)`
FROM
    shipping AS s
        INNER JOIN
    delivery AS d ON s.shipment_id = d.shipment_id
GROUP BY s.priority
ORDER BY `Delivery Success Rate (%)` DESC;


-- =====================================================
 # Q12: DELIVERY PERFORMANCE BY VEHICLE TYPE
-- =====================================================
SELECT 
    v.vehicle_type AS `Vehicle Type`,
    COUNT(s.shipment_id) AS `Total Shipments`,
    SUM(CASE
        WHEN d.status = 'Delivered' THEN 1
        ELSE 0
    END) AS `Delivered Shipments`,
    SUM(CASE
        WHEN d.status = 'Delayed' THEN 1
        ELSE 0
    END) AS `Delayed Shipments`,
    ROUND(AVG(d.delay_hours), 2) AS `Average Delay Hours`,
    ROUND(SUM(CASE
                WHEN d.status = 'Delivered' THEN 1
                ELSE 0
            END) * 100.0 / COUNT(s.shipment_id),
            2) AS `Delivery Success Rate (%)`
FROM
    shipping AS s
        INNER JOIN
    delivery AS d ON s.shipment_id = d.shipment_id
        INNER JOIN
    vehicle AS v ON s.vehicle_id = v.vehicle_id
GROUP BY v.vehicle_type
ORDER BY `Delivery Success Rate (%)` DESC;



-- =====================================================
 # Q13 – CUSTOMER SATISFACTION AND DELIVERY DELAY
-- =====================================================
SELECT 
    d.status AS `Delivery Status`,
    COUNT(f.delivery_id) AS `Total Feedback`,
    ROUND(AVG(d.delay_hours), 2) AS `Average Delay Hours`,
    ROUND(AVG(f.rating), 2) AS `Average Customer Rating`,
    MIN(f.rating) AS `Lowest Customer Rating`,
    MAX(f.rating) AS `Highest Customer Rating`
FROM
    delivery AS d
        INNER JOIN
    feedback AS f ON d.delivery_id = f.delivery_id
GROUP BY d.status
ORDER BY `Average Customer Rating` DESC;

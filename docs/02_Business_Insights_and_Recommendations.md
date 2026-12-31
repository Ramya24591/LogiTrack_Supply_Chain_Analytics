# LogiTrack – Business Insights and Recommendations

## 1. Introduction

This document presents the business insights obtained from SQL analysis of the LogiTrack Supply Chain and Logistics dataset.

The purpose is to convert SQL query results into meaningful business observations and practical recommendations.

The analysis covers:
- Overall delivery performance
- Route performance
- Driver performance
- Warehouse performance
- Monthly delivery trends
- Vehicle utilization
- Customer feedback
- Distance-based delay analysis
- Driver experience analysis
- Day-of-week delivery performance
- Additional business analysis

## 2. Business Insights – GUVI Questions

### Q1. Overall Delivery Performance

**What does this analysis describe?**

It provides an overall picture of shipment and delivery performance.

**Key results:**
- Total shipments: 3,000
- Total delivery records: 3,000
- Delivered shipments: 2,232
- Delayed shipments: 480
- Cancelled shipments: 141
- In-transit shipments: 147
- Delivered percentage: 74.40%
- Average delay among delayed deliveries: 25.39 hours

**Observation:**

Only 74.40% of shipments have been delivered. There are 480 delayed shipments and 141 cancelled shipments.

**Interpretation:**

The delivery success rate indicates that the business has opportunities to improve delivery reliability. The average delay among delayed deliveries is also considerable.

**Business impact:**

Delivery delays can affect customer satisfaction, operational efficiency and the company's reputation.

**Recommendations:**
- Investigate the main causes of delivery delays.
- Monitor delayed shipments regularly.
- Improve delivery planning and scheduling.
- Identify the reasons for shipment cancellations.
- Establish performance targets for delivery success.

---

### Q2. Average Delay by Route Type

**What does this analysis describe?**

It compares delivery delays across Standard, Economy and Express routes.

**Key results:**

| Route Type | Delayed Shipments | Average Delay (Hours) |
|---|---:|---:|
| Standard | 273 | 24.78 |
| Economy | 108 | 25.84 |
| Express | 99 | 26.60 |

**Observation:**

Express routes have the highest average delay of 26.60 hours. Standard routes have the highest number of delayed shipments.

**Interpretation:**

The Express category has a higher average delay among delayed shipments, while Standard routes contribute the largest delayed shipment count.

**Business impact:**

Customers selecting faster delivery services may not receive the expected delivery experience.

**Recommendations:**
- Investigate delays affecting Express routes.
- Examine route distance, traffic and scheduling conditions.
- Monitor Standard routes because of their higher delayed shipment volume.
- Review whether delivery promises match actual route performance.

---

### Q3. Top Performing Drivers

**What does this analysis describe?**

It identifies drivers with strong customer ratings and delivery performance.

**Key results – Top 10 drivers by rating:**

| Driver | Experience (Years) | Rating | Total Shipments | Delivered |
|---|---:|---:|---:|---:|
| Rohan Shah | 12 | 4.87 | 41 | 35 |
| Ganesh Rao | 19 | 4.76 | 39 | 27 |
| Amit Kumar | 15 | 4.69 | 32 | 30 |
| Ramesh Yadav | 7 | 4.64 | 43 | 33 |
| Tarun Kumar | 19 | 4.63 | 44 | 34 |
| Sanjay Joshi | 16 | 4.63 | 45 | 34 |
| Varun Iyer | 16 | 4.56 | 55 | 46 |
| Naresh Nair | 15 | 4.53 | 48 | 34 |
| Suresh Menon | 15 | 4.52 | 24 | 19 |
| Tarun Sharma | 12 | 4.51 | 53 | 42 |

**Observation:**

Rohan Shah has the highest driver rating of 4.87. The top-rated drivers have different experience levels and shipment volumes.

**Interpretation:**

Driver experience alone does not determine performance. Customer ratings, delivery counts and delayed shipments should be considered together.

**Business impact:**

Identifying high-performing drivers can help the company improve service quality and develop effective driver training programmes.

**Recommendations:**
- Recognize consistently high-performing drivers.
- Study the practices followed by successful drivers.
- Provide targeted training to drivers who need improvement.
- Evaluate drivers using ratings, delivery success and workload together.

---

### Q4. Delivery Performance by Warehouse

**What does this analysis describe?**

It compares delivery success across warehouses.

**Key results:**

| Warehouse | City | Total Shipments | Delivered | Delayed | Success Rate (%) |
|---|---|---:|---:|---:|---:|
| Warehouse_2 | Delhi | 218 | 170 | 30 | 77.98 |
| Warehouse_15 | Patna | 194 | 151 | 20 | 77.84 |
| Warehouse_10 | Lucknow | 166 | 129 | 22 | 77.71 |
| Warehouse_11 | Chandigarh | 227 | 176 | 30 | 77.53 |
| Warehouse_1 | Mumbai | 204 | 156 | 33 | 76.47 |
| Warehouse_5 | Chennai | 196 | 148 | 34 | 75.51 |
| Warehouse_3 | Bangalore | 195 | 147 | 31 | 75.38 |
| Warehouse_13 | Indore | 199 | 148 | 29 | 74.37 |
| Warehouse_7 | Pune | 201 | 149 | 37 | 74.13 |
| Warehouse_12 | Kochi | 210 | 154 | 40 | 73.33 |
| Warehouse_8 | Ahmedabad | 212 | 155 | 34 | 73.11 |
| Warehouse_6 | Kolkata | 219 | 160 | 34 | 73.06 |
| Warehouse_4 | Hyderabad | 187 | 136 | 29 | 72.73 |
| Warehouse_14 | Nagpur | 199 | 137 | 38 | 68.84 |
| Warehouse_9 | Jaipur | 173 | 116 | 39 | 67.05 |

**Observation:**

Warehouse_2 has the highest delivery success rate of 77.98%. Warehouse_9 has the lowest rate of 67.05%.

**Interpretation:**

Delivery performance varies across warehouses. Warehouse_9 requires further investigation to understand the reasons for its lower success rate.

**Business impact:**

Poor warehouse-level performance can affect delivery reliability, resource utilization and customer satisfaction.

**Recommendations:**
- Investigate the operational processes at Warehouse_9.
- Compare warehouse staffing, dispatch planning and route allocation.
- Study the practices of high-performing warehouses.
- Monitor warehouse delivery success rates regularly.

---

### Q5. Monthly Delivery Trends

**What does this analysis describe?**

It identifies changes in delivery performance across months and years.

**Key results:**

| Year | Month | Total Shipments | Delivered | Delayed | Success Rate (%) |
|---|---|---:|---:|---:|---:|
| 2024 | January | 101 | 81 | 6 | 80.20 |
| 2024 | February | 106 | 88 | 3 | 83.02 |
| 2024 | March | 94 | 74 | 4 | 78.72 |
| 2024 | April | 115 | 102 | 2 | 88.70 |
| 2024 | May | 128 | 115 | 2 | 89.84 |
| 2024 | June | 93 | 82 | 2 | 88.17 |
| 2024 | July | 109 | 90 | 7 | 82.57 |
| 2024 | August | 97 | 83 | 3 | 85.57 |
| 2024 | September | 78 | 69 | 1 | 88.46 |
| 2024 | October | 119 | 98 | 9 | 82.35 |
| 2024 | November | 111 | 95 | 5 | 85.59 |
| 2024 | December | 87 | 67 | 3 | 77.01 |
| 2025 | January | 116 | 95 | 5 | 81.90 |
| 2025 | February | 91 | 80 | 2 | 87.91 |
| 2025 | March | 110 | 98 | 4 | 89.09 |
| 2025 | April | 104 | 93 | 2 | 89.42 |
| 2025 | May | 101 | 81 | 6 | 80.20 |
| 2025 | June | 83 | 70 | 2 | 84.34 |
| 2025 | July | 104 | 88 | 3 | 84.62 |
| 2025 | August | 104 | 90 | 1 | 86.54 |
| 2025 | September | 101 | 91 | 4 | 90.10 |
| 2025 | October | 103 | 92 | 4 | 89.32 |
| 2025 | November | 108 | 85 | 7 | 78.70 |
| 2025 | December | 119 | 99 | 2 | 83.19 |
| 2026 | January | 5 | 4 | 0 | 80.00 |

**Observation:**

The highest monthly success rate in the displayed results is 90.10% in September 2025. The lowest is 77.01% in December 2024.

**Interpretation:**

Delivery performance changes from month to month. Some months show better delivery success than others.

**Business impact:**

Monthly performance analysis can help the company identify periods that require additional resources or operational improvements.

**Recommendations:**
- Investigate months with lower delivery success.
- Plan staffing and vehicle availability based on shipment demand.
- Monitor monthly delivery trends.
- Check whether seasonal or operational factors contribute to delays.

**Note:** January 2026 has only 5 shipments in the displayed results. It should not be compared directly with full months without considering the smaller sample size.

---

### Q6. Vehicle Utilization

**What does this analysis describe?**

It examines how effectively vehicle capacity is being used for shipments.

**Key results – Selected vehicles:**

| Vehicle ID | Type | Capacity (kg) | Total Shipments | Total Weight (kg) | Average Weight (kg) | Utilization (%) |
|---:|---|---:|---:|---:|---:|---:|
| 3 | Bike | 30 | 68 | 1238.04 | 18 | 60.69 |
| 7 | Bike | 38 | 84 | 1903.42 | 23 | 59.63 |
| 20 | Bike | 35 | 73 | 1421.64 | 19 | 55.64 |
| 33 | Bike | 78 | 69 | 2926.53 | 42 | 54.38 |
| 28 | Bike | 54 | 76 | 2225.33 | 29 | 54.22 |
| 42 | Truck | 3212 | 78 | 128464.25 | 1647 | 51.28 |
| 14 | Van | 694 | 65 | 23072.99 | 355 | 51.15 |

**Observation:**

Vehicle utilization varies across vehicles. Vehicle_3 has the highest utilization in the displayed results at 60.69%.

**Interpretation:**

Some vehicles carry a higher proportion of their available capacity than others. This may indicate opportunities to improve shipment allocation.

**Business impact:**

Better vehicle utilization can help reduce unused capacity and improve transportation efficiency.

**Recommendations:**
- Review vehicle allocation and shipment planning.
- Group compatible shipments where practical.
- Investigate vehicles with consistently low utilization.
- Avoid overloading vehicles beyond their capacity.

**Note:** The displayed results are a selected portion of the vehicle analysis. Utilization is based on average shipment weight divided by vehicle capacity.

---

### Q7. Customer Rating by Delivery Status

**What does this analysis describe?**

It examines the relationship between delivery status and customer feedback.

**Key results:**

| Delivery Status | Total Feedback | Average Rating | Highest Rating | Lowest Rating |
|---|---:|---:|---:|---:|
| Delivered | 2232 | 4.35 | 5 | 3 |
| Delayed | 480 | 2.91 | 4 | 2 |
| In-Transit | 147 | 2.02 | 3 | 1 |
| Cancelled | 141 | 1.91 | 3 | 1 |

**Observation:**

Delivered shipments have the highest average rating of 4.35. Delayed shipments have a lower average rating of 2.91.

**Interpretation:**

Delivery status appears to be associated with customer satisfaction. Customers generally provide higher ratings for delivered shipments than for delayed or cancelled shipments.

**Business impact:**

Poor delivery experiences may reduce customer satisfaction and affect customer retention.

**Recommendations:**
- Improve delivery reliability.
- Inform customers proactively about delays.
- Investigate reasons for cancellations.
- Follow up with customers who report poor delivery experiences.

---

### Q8. Delay Analysis by Distance Category

**What does this analysis describe?**

It compares delivery delays across Short, Medium, Long and Very Long distance categories.

**Key results:**

| Distance Category | Total Shipments | Delayed Shipments | Average Delay (Hours) | Delayed (%) |
|---|---:|---:|---:|---:|
| Short | 772 | 129 | 6.73 | 16.7098 |
| Long | 750 | 125 | 6.59 | 16.6667 |
| Medium | 735 | 116 | 6.44 | 15.7823 |
| Very Long | 743 | 110 | 5.82 | 14.8048 |

**Observation:**

Short-distance shipments have the highest average delay of 6.73 hours and the highest delayed percentage of approximately 16.71%.

**Interpretation:**

Longer distances do not necessarily result in higher delays in this dataset. Short-distance deliveries may be affected by other factors such as local traffic, dispatch processes or scheduling.

**Business impact:**

The company should not assume that only long-distance routes require delay-reduction measures.

**Recommendations:**
- Investigate short-distance delivery delays.
- Review local traffic and dispatch conditions.
- Compare actual travel time with planned delivery time.
- Identify operational bottlenecks in each distance category.

---

### Q9. Driver Performance by Experience Level

**What does this analysis describe?**

It compares shipment and rating performance across driver experience categories.

**Key results:**

| Experience Category | Total Shipments | Average Driver Rating | Delivered Status Count |
|---|---:|---:|---:|
| Expert (>15 Years) | 680 | 4.29 | 501 |
| Junior Level (1–5 Years) | 905 | 3.66 | 657 |
| Mid Level (6–10 Years) | 789 | 3.90 | 586 |
| Senior Level (11–15 Years) | 626 | 4.19 | 488 |

**Observation:**

Expert drivers have the highest average rating of 4.29. Junior drivers have the lowest average rating of 3.66.

**Interpretation:**

The results suggest that driver experience may be associated with customer ratings. However, other factors such as workload, routes and vehicle conditions may also influence performance.

**Business impact:**

Understanding performance by experience level can help the company design suitable training and mentoring programmes.

**Recommendations:**
- Provide additional training to junior drivers.
- Introduce mentoring by experienced drivers.
- Monitor ratings and delivery performance by experience group.
- Evaluate performance using more than experience alone.

---

### Q10. Day-of-Week Delivery Performance

**What does this analysis describe?**

It compares delivery performance across the seven days of the week.

**Key results:**

| Delivery Day | Total Shipments | Delivered | Delayed | Average Delay (Hours) | Success Rate (%) |
|---|---:|---:|---:|---:|---:|
| Monday | 418 | 304 | 78 | 6.69 | 72.73 |
| Tuesday | 421 | 303 | 71 | 6.54 | 71.97 |
| Wednesday | 417 | 320 | 63 | 6.26 | 76.74 |
| Thursday | 430 | 313 | 67 | 6.11 | 72.79 |
| Friday | 411 | 295 | 85 | 7.51 | 71.78 |
| Saturday | 462 | 359 | 52 | 5.36 | 77.71 |
| Sunday | 441 | 338 | 64 | 6.45 | 76.64 |

**Observation:**

Saturday has the highest delivery success rate of 77.71% and the lowest average delay of 5.36 hours. Friday has the lowest success rate of 71.78% and the highest average delay of 7.51 hours.

**Interpretation:**

Delivery performance differs across days. Friday may require further investigation to identify possible operational bottlenecks.

**Business impact:**

Day-wise analysis can help the company plan driver availability, dispatch schedules and vehicle allocation more effectively.

**Recommendations:**
- Investigate Friday delivery delays.
- Review staffing and vehicle availability by weekday.
- Study the operational practices contributing to Saturday's better performance.
- Monitor day-wise delivery performance regularly.

---

## 3. Additional Business Insights

These three questions extend the GUVI-required analysis and provide further operational insights.

### A1. Shipment Priority Analysis

**What does this analysis describe?**

It compares delivery performance for Medium, High and Low priority shipments.

**Key results:**

| Priority | Total Shipments | Delivered | Delayed | Average Delay (Hours) | Success Rate (%) |
|---|---:|---:|---:|---:|---:|
| Medium | 1825 | 1373 | 278 | 6.36 | 75.23 |
| High | 605 | 453 | 92 | 5.93 | 74.88 |
| Low | 570 | 406 | 110 | 7.02 | 71.23 |

**Observation:**

Low-priority shipments have the lowest delivery success rate of 71.23% and the highest average delay of 7.02 hours.

**Interpretation:**

Low-priority shipments may be receiving less favorable scheduling or resource allocation. This requires further investigation before concluding that priority is the cause.

**Business impact:**

Poor performance in low-priority shipments can affect overall delivery reliability and customer experience.

**Recommendations:**
- Review scheduling practices for low-priority shipments.
- Ensure that low priority does not result in unnecessary delays.
- Monitor delivery performance across all priority categories.

---

### A2. Delivery Performance by Vehicle Type

**What does this analysis describe?**

It compares delivery performance among Bikes, Vans and Trucks.

**Key results:**

| Vehicle Type | Total Shipments | Delivered | Delayed | Average Delay (Hours) | Success Rate (%) |
|---|---:|---:|---:|---:|---:|
| Bike | 718 | 552 | 105 | 5.94 | 76.88 |
| Van | 823 | 606 | 137 | 6.13 | 73.63 |
| Truck | 1459 | 1074 | 238 | 6.78 | 73.61 |

**Observation:**

Bikes have the highest delivery success rate of 76.88% and the lowest average delay of 5.94 hours. Trucks account for the largest shipment volume and have the highest average delay.

**Interpretation:**

Vehicle type may be associated with delivery performance. However, shipment weight, route distance and delivery conditions should also be considered.

**Business impact:**

Vehicle selection and allocation can influence delivery efficiency and customer satisfaction.

**Recommendations:**
- Review truck route planning and loading practices.
- Match vehicle type with shipment weight and route requirements.
- Investigate the factors contributing to better bike delivery performance.
- Monitor vehicle-type performance regularly.

---

### A3. Customer Feedback and Delivery Status

**What does this analysis describe?**

It compares customer feedback, average delay and ratings for each delivery status.

**Key results:**

| Delivery Status | Total Feedback | Average Delay (Hours) | Average Rating | Lowest Rating | Highest Rating |
|---|---:|---:|---:|---:|---:|
| Delivered | 2232 | 3.14 | 4.35 | 3 | 5 |
| Delayed | 480 | 25.39 | 2.91 | 2 | 4 |
| In-Transit | 147 | 0.00 | 2.02 | 1 | 3 |
| Cancelled | 141 | 0.00 | 1.91 | 1 | 3 |

**Observation:**

Delivered shipments have the highest average customer rating of 4.35. Cancelled shipments have the lowest average rating of 1.91.

**Interpretation:**

Customer satisfaction is lower for delayed and cancelled deliveries. The zero average delay for in-transit and cancelled shipments should not be interpreted as proof that these shipments experienced no delay; it may reflect how delay values are recorded for those statuses.

**Business impact:**

Poor delivery experiences can reduce customer confidence and satisfaction.

**Recommendations:**
- Improve communication about delayed shipments.
- Investigate cancellation reasons.
- Collect customer feedback consistently.
- Review delay calculations and missing or zero values before making operational decisions.

---

## 4. Overall Business Recommendations

Based on the analyses, the following actions are recommended:

1. **Improve delivery success:** Investigate delayed and cancelled shipments and establish measurable delivery targets.
2. **Improve route planning:** Examine Express and Standard route delays and identify route-specific bottlenecks.
3. **Strengthen driver performance:** Provide targeted training and mentoring based on performance results.
4. **Improve warehouse operations:** Investigate lower-performing warehouses and compare their processes with higher-performing warehouses.
5. **Improve vehicle utilization:** Allocate vehicles according to shipment weight, capacity and route requirements.
6. **Improve customer satisfaction:** Communicate delays proactively and investigate negative feedback.
7. **Use trend monitoring:** Monitor monthly and weekday delivery performance to support operational planning.
8. **Improve data quality:** Validate delay values, delivery statuses and feedback records before using them for business decisions.

## 5. Important Data and Analysis Notes

- These findings are based on the SQL outputs available during project analysis.
- Correlation or association does not automatically prove causation.
- Some metrics use different denominators. For example, delivery success rates may be calculated using delivery records rather than all shipment records.
- The vehicle utilization figures should be interpreted according to the formula used in the SQL query.
- The January 2026 monthly result contains only five shipments in the displayed output.
- The customer feedback analysis should be checked for one-to-one or one-to-many relationships before interpreting feedback counts as unique customers.
- Before final submission, verify that all SQL queries, table relationships and calculations are consistent.

## 6. Conclusion

The LogiTrack analysis identifies important opportunities to improve supply chain and logistics performance.

The major areas requiring attention are delivery reliability, route delays, warehouse performance, vehicle utilization and customer satisfaction.

The SQL analysis provides measurable evidence for identifying operational issues. The recommendations can support better planning, resource allocation and customer service.

These findings will also guide the development of the interactive Streamlit dashboard, where business users can explore delivery performance through KPIs, charts and filters.

---

**Project:** LogiTrack – Supply Chain & Logistics Performance Analytics  
**Document:** Business Insights and Recommendations  
**Analysis Tool:** MySQL  
**Next Stage:** Streamlit Interactive Dashboard

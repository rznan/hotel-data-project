-- Querry 1 - For PowerBI

CREATE TEMPORARY TABLE IF NOT EXISTS hotels AS (
    SELECT * FROM `2018`
    UNION
    SELECT * FROM `2019`
    UNION
    SELECT * FROM `2020`
);


SELECT
    *
FROM
    hotels
    LEFT JOIN market_segment
        ON hotels.market_segment = market_segment.market_segment
    LEFT JOIN meal_cost
        ON meal_cost.meal = hotels.meal

-- Querry 2 - Growth Analysis

SELECT
    arrival_date_year as year,
    hotel,
    SUM((stays_in_weekend_nights + stays_in_week_nights) * adr) as revenue,
FROM
    hotels
GROUP BY
    arrival_date_year,
    hotel
;


-- Querry 3 - Parking Analysis - For PowerBI

CREATE TEMPORARY TABLE IF NOT EXISTS hotels AS (
    SELECT * FROM `2018`
    UNION
    SELECT * FROM `2019`
    UNION
    SELECT * FROM `2020`
);


SELECT
    *
FROM
    hotels
    LEFT JOIN market_segment
        ON hotels.market_segment = market_segment.market_segment
    LEFT JOIN meal_cost
        ON meal_cost.meal = hotels.meal


WITH RECURSIVE calendario_estadia AS (
    SELECT
        `index`,
        required_car_parking_spaces,
        STR_TO_DATE(
          CONCAT(
            arrival_date_year, '-',
            arrival_date_month, '-',
            LPAD(arrival_date_day_of_month, 2, '0')
          ),
          '%Y-%M-%d'
        ) AS dia_estacionamento,
        1 AS noite_atual,
        (COALESCE(stays_in_weekend_nights, 0) + COALESCE(stays_in_week_nights, 0)) AS total_noites
    FROM hotels
    WHERE required_car_parking_spaces > 0
      AND (COALESCE(stays_in_weekend_nights, 0) + COALESCE(stays_in_week_nights, 0)) > 0

    UNION ALL

    SELECT
        `index`,
        required_car_parking_spaces,
        DATE_ADD(dia_estacionamento, INTERVAL 1 DAY),
        noite_atual + 1,
        total_noites
    FROM calendario_estadia
    WHERE noite_atual < total_noites
      AND dia_estacionamento IS NOT NULL
)
SELECT
    dia_estacionamento AS parking_date,
    COUNT(*) AS total_parking_reserves_in_day,
    SUM(required_car_parking_spaces) AS total_used_parking_slots_in_day
FROM calendario_estadia
WHERE dia_estacionamento IS NOT NULL
GROUP BY dia_estacionamento
ORDER BY dia_estacionamento;


-- Querry 4 - For PowerBI

SELECT * FROM market_segment;

-- Querry 5 - For PowerBI

SELECT * FROM meal_cost;

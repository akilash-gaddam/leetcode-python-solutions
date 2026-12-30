# Write your MySQL query statement below
select w.id from weather w left join weather q on datediff( w.recorddate , q.recorddate) = 1 where w.temperature > q.temperature;
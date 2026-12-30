# Write your MySQL query statement below
select e.name as Employee from employee e left join employee a on a.id = e.managerid where e.salary >a.salary;
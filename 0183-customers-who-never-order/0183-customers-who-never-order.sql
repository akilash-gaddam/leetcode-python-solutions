# Write your MySQL query statement below
select c.name as Customers from customers c left join orders o on o.customerId = c.Id where o.customerid is null;
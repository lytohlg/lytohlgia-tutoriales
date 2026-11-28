-- Cuántas tablas tiene la base (una base de Odoo con ventas pasa de 200).
SELECT count(*) AS tablas,
       count(*) FILTER (WHERE tablename LIKE 'sale_%') AS tablas_de_venta
  FROM pg_tables WHERE schemaname = 'public';

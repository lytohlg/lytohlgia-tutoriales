-- El usuario con el que Odoo se conecta a PostgreSQL.
-- Es idempotente: se puede ejecutar varias veces sin romper nada.
DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'odoo') THEN
        CREATE ROLE odoo LOGIN SUPERUSER PASSWORD 'odoo';
    END IF;
END
$$;

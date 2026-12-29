-- Execute uma vez no banco antigo, com candidatura.id sem identidade.
BEGIN;
ALTER TABLE candidatura ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY;
SELECT setval(
    pg_get_serial_sequence('candidatura', 'id'),
    GREATEST(COALESCE(MAX(id)::bigint, 0) + 1, 1),
    false
)
FROM candidatura;
COMMIT;

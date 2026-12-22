-- The free copy count set to 64 (applied live 2026-12-22).
update public.config set value = '64'::jsonb where key = 'ledger_free_limit';

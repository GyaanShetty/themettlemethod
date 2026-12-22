-- Count clicks on the Ledger buttons (applied live 2026-12-22).
alter table public.events drop constraint if exists events_name_check;
alter table public.events add constraint events_name_check check (name = any (array['visit','signup','oath','seal','vow','post','upgrade_view','upgrade_paid','cancel','invite_sent','invite_joined','external_call','publish_failed','ledger_click']));
drop policy "site logs events" on public.events;
create policy "site logs events" on public.events for insert to anon, authenticated
  with check ((name = any (array['visit','signup','oath','seal','vow','post','upgrade_view','invite_sent','ledger_click'])) and ((user_id is null) or (user_id = (select auth.uid()))) and (pg_column_size(props) <= 2048));

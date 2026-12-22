-- The Ledger, free for the first hundred members (applied live 2026-12-22).
insert into public.config(key,value,is_public,note) values
 ('ledger_url','null'::jsonb,false,'Public duplicate link of The Ledger Notion template. Given only to members who hold a claim.'),
 ('ledger_free_limit','100'::jsonb,true,'How many members get The Ledger free.')
on conflict (key) do nothing;

create table public.ledger_claims (
  user_id uuid primary key references public.profiles(id) on delete cascade,
  claim_no integer not null unique check (claim_no >= 1),
  claimed_at timestamptz not null default now(),
  emailed_at timestamptz
);
alter table public.ledger_claims enable row level security;
create policy "own ledger claim read" on public.ledger_claims for select to authenticated using ((select auth.uid()) = user_id);
revoke insert, update, delete on public.ledger_claims from anon, authenticated;

create function private.claim_ledger(p_user uuid) returns integer
language plpgsql security definer set search_path = '' as $$
declare n integer; lim integer;
begin
  select claim_no into n from public.ledger_claims where user_id = p_user;
  if n is not null then return n; end if;
  if exists (select 1 from public.admins a where a.user_id = p_user) then return null; end if;
  if not exists (select 1 from public.profiles p where p.id = p_user) then return null; end if;
  perform pg_advisory_xact_lock(hashtext('ledger_claims'));
  select coalesce((value)::text::integer,100) into lim from public.config where key='ledger_free_limit';
  select count(*) into n from public.ledger_claims;
  if n >= coalesce(lim,100) then return null; end if;
  insert into public.ledger_claims(user_id, claim_no) values (p_user, n + 1) on conflict (user_id) do nothing;
  select claim_no into n from public.ledger_claims where user_id = p_user;
  return n;
end $$;
revoke all on function private.claim_ledger(uuid) from public, anon, authenticated;

create function private.ledger_status() returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object(
    'claimed', (select count(*) from public.ledger_claims),
    'limit', coalesce((select (value)::text::integer from public.config where key='ledger_free_limit'),100),
    'mine', (select claim_no from public.ledger_claims where user_id = (select auth.uid())),
    'url', case when exists (select 1 from public.ledger_claims where user_id = (select auth.uid()))
                  or exists (select 1 from public.admins where user_id = (select auth.uid()))
                then (select value #>> '{}' from public.config where key='ledger_url') end)
$$;
revoke all on function private.ledger_status() from public;
grant usage on schema private to anon, authenticated;
grant execute on function private.ledger_status() to anon, authenticated;
create function public.ledger_status() returns jsonb language sql stable security invoker set search_path = ''
as $$ select private.ledger_status() $$;
revoke all on function public.ledger_status() from public;
grant execute on function public.ledger_status() to anon, authenticated;

create function public.claim_ledger_for(p_user uuid) returns integer language sql volatile security invoker set search_path = ''
as $$ select private.claim_ledger(p_user) $$;
revoke all on function public.claim_ledger_for(uuid) from public, anon, authenticated;
grant usage on schema private to service_role;
grant execute on function private.claim_ledger(uuid) to service_role;
grant execute on function public.claim_ledger_for(uuid) to service_role;

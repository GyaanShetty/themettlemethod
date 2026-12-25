-- War Room: one admin-only read call plus two admin actions (applied live 2026-12-25).
-- private.is_admin() already exists (admins table check).
CREATE OR REPLACE FUNCTION public.war_room(p_days integer DEFAULT 60)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$ select private.war_room(p_days) $function$
;

CREATE OR REPLACE FUNCTION public.war_room_remove_post(p_id bigint)
 RETURNS void
 LANGUAGE sql
 SET search_path TO ''
AS $function$ select private.war_room_remove_post(p_id) $function$
;

CREATE OR REPLACE FUNCTION public.war_room_set(p_key text, p_value jsonb)
 RETURNS void
 LANGUAGE sql
 SET search_path TO ''
AS $function$ select private.war_room_set(p_key, p_value) $function$
;

CREATE OR REPLACE FUNCTION private.war_room(p_days integer DEFAULT 60)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare d0 date := (now() at time zone 'Asia/Kolkata')::date - greatest(7, least(coalesce(p_days,60), 365)) + 1;
        today date := (now() at time zone 'Asia/Kolkata')::date;
begin
  if not private.is_admin() then raise exception 'not allowed' using errcode = '42501'; end if;
  return jsonb_build_object(
   'as_of', now(),
   'totals', jsonb_build_object(
      'members', (select count(*) from public.profiles),
      'members_7d', (select count(*) from public.profiles where created_at >= now() - interval '7 days'),
      'members_today', (select count(*) from public.profiles where (created_at at time zone 'Asia/Kolkata')::date = today),
      'active_today', (select count(distinct user_id) from public.days where day = today and (oath_at is not null or sealed_at is not null)),
      'active_7d', (select count(distinct user_id) from public.days where day > today - 7 and (oath_at is not null or sealed_at is not null)),
      'sealed_today', (select count(*) from public.days where day = today and sealed_at is not null),
      'seals_all', (select count(*) from public.days where sealed_at is not null),
      'flames_lit', (select count(*) from public.standings where flame_lit),
      'posts', (select count(*) from public.posts),
      'vows', (select count(*) from public.vows),
      'ledger_claimed', (select count(*) from public.ledger_claims),
      'ledger_limit', coalesce((select (value)::text::integer from public.config where key='ledger_free_limit'),0),
      'ledger_clicks', (select count(*) from public.events where name='ledger_click'),
      'visits_7d', (select count(*) from public.events where name='visit' and ts >= now() - interval '7 days'),
      'subscribers', (select count(*) from public.subscriptions where status = 'active'),
      'revenue_cents', (select coalesce(sum(amount_cents),0) from public.payments)
   ),
   'daily', (select coalesce(jsonb_agg(jsonb_build_object(
        'day', g::date,
        'joined', (select count(*) from public.profiles p where (p.created_at at time zone 'Asia/Kolkata')::date = g::date),
        'active', (select count(distinct user_id) from public.days x where x.day = g::date and (x.oath_at is not null or x.sealed_at is not null)),
        'sealed', (select count(*) from public.days x where x.day = g::date and x.sealed_at is not null),
        'visits', (select count(*) from public.events e where e.name='visit' and (e.ts at time zone 'Asia/Kolkata')::date = g::date),
        'ledger_clicks', (select count(*) from public.events e where e.name='ledger_click' and (e.ts at time zone 'Asia/Kolkata')::date = g::date),
        'claims', (select count(*) from public.ledger_claims c where (c.claimed_at at time zone 'Asia/Kolkata')::date = g::date)
      ) order by g), '[]'::jsonb) from generate_series(d0, today, interval '1 day') g),
   'cumulative_start', (select count(*) from public.profiles where (created_at at time zone 'Asia/Kolkata')::date < d0),
   'pillars', (select jsonb_build_object(
        'mind', count(*) filter (where ticks->>'mind'='true'),
        'body', count(*) filter (where ticks->>'body'='true'),
        'faith', count(*) filter (where ticks->>'faith'='true'),
        'relationships', count(*) filter (where ticks->>'relationships'='true'))
      from public.days where day >= d0),
   'ranks', (select coalesce(jsonb_agg(jsonb_build_object('rank', rank, 'n', n) order by rank), '[]'::jsonb)
      from (select coalesce(s.rank,1) rank, count(*) n from public.profiles p left join public.standings s on s.user_id = p.id group by 1) r),
   'ledger_by_button', (select coalesce(jsonb_object_agg(k, n), '{}'::jsonb) from
      (select coalesce(props->>'which','?')||' · '||coalesce(props->>'where','?') k, count(*) n from public.events where name='ledger_click' group by 1) b),
   'events', (select coalesce(jsonb_object_agg(name, n), '{}'::jsonb) from
      (select name, count(*) n from public.events where ts >= now() - interval '30 days' group by 1) e),
   'members', (select coalesce(jsonb_agg(m order by m->>'joined' desc), '[]'::jsonb) from (
      select jsonb_build_object(
        'id', p.id, 'no', p.member_no, 'name', p.display_name, 'email', u.email,
        'provider', u.raw_app_meta_data->>'provider',
        'joined', p.created_at, 'last_seen', u.last_sign_in_at, 'tier', p.tier,
        'days_kept', coalesce(s.days_kept,0), 'rank', coalesce(s.rank,1), 'flame', coalesce(s.flame_lit,false),
        'last_sealed', s.last_sealed, 'ledger_no', c.claim_no,
        'admin', exists (select 1 from public.admins a where a.user_id = p.id),
        'posts', (select count(*) from public.posts x where x.user_id = p.id)) m
      from public.profiles p left join auth.users u on u.id = p.id
      left join public.standings s on s.user_id = p.id
      left join public.ledger_claims c on c.user_id = p.id) mm),
   'posts_recent', (select coalesce(jsonb_agg(jsonb_build_object('id', x.id, 'body', x.body, 'council', x.council, 'at', x.created_at, 'name', p.display_name) order by x.created_at desc), '[]'::jsonb)
      from (select * from public.posts order by created_at desc limit 50) x left join public.profiles p on p.id = x.user_id),
   'config', (select coalesce(jsonb_object_agg(key, value), '{}'::jsonb) from public.config where key in ('ledger_url','ledger_free_limit','publish_live','posting_time_ist','email_provider','inner_checkout_url'))
  );
end $function$
;

CREATE OR REPLACE FUNCTION private.war_room_remove_post(p_id bigint)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not private.is_admin() then raise exception 'not allowed' using errcode = '42501'; end if;
  delete from public.posts where id = p_id;
end $function$
;

CREATE OR REPLACE FUNCTION private.war_room_set(p_key text, p_value jsonb)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not private.is_admin() then raise exception 'not allowed' using errcode = '42501'; end if;
  if p_key = 'ledger_free_limit' then
    if jsonb_typeof(p_value) <> 'number' or (p_value)::text::integer < (select count(*) from public.ledger_claims) or (p_value)::text::integer > 100000 then
      raise exception 'limit must be a whole number, at least the copies already claimed'; end if;
  elsif p_key = 'ledger_url' then
    if not (p_value = 'null'::jsonb or (jsonb_typeof(p_value)='string' and (p_value #>> '{}') ~ '^https://')) then raise exception 'link must start with https://'; end if;
  elsif p_key = 'posting_time_ist' then
    if not (jsonb_typeof(p_value)='string' and (p_value #>> '{}') ~ '^[0-2][0-9]:[0-5][0-9]$') then raise exception 'time must look like 06:15'; end if;
  else raise exception 'that setting cannot be changed here'; end if;
  update public.config set value = p_value, updated_at = now(), updated_by = (select auth.uid()) where key = p_key;
end $function$
;

revoke all on function private.war_room(integer) from public, anon;
grant execute on function private.war_room(integer) to authenticated;
revoke all on function public.war_room(integer) from public, anon;
grant execute on function public.war_room(integer) to authenticated;
revoke all on function private.war_room_set(text, jsonb) from public, anon;
grant execute on function private.war_room_set(text, jsonb) to authenticated;
revoke all on function public.war_room_set(text, jsonb) from public, anon;
grant execute on function public.war_room_set(text, jsonb) to authenticated;
revoke all on function private.war_room_remove_post(bigint) from public, anon;
grant execute on function private.war_room_remove_post(bigint) to authenticated;
revoke all on function public.war_room_remove_post(bigint) from public, anon;
grant execute on function public.war_room_remove_post(bigint) to authenticated;

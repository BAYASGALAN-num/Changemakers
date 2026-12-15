create table if not exists public.socratic_sessions (id text primary key, state jsonb not null, created_at timestamptz not null default now());
alter table public.socratic_sessions enable row level security;
revoke all on public.socratic_sessions from anon, authenticated;
grant select, insert, update, delete on public.socratic_sessions to service_role;
-- No browser policies: only server service_role. Do not expose service_role key.

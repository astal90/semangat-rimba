-- Semangat Rimba: jadual watak pemain. Tampal semua ini di Supabase > SQL Editor, tekan Run.
create table if not exists public.watak (
  id uuid primary key default gen_random_uuid(),
  pemilik uuid not null default auth.uid() references auth.users on delete cascade,
  nama text not null check (char_length(nama) between 3 and 14 and nama ~ '^[A-Za-z0-9_ ]+$'),
  data jsonb not null default '{}'::jsonb,
  dikemas timestamptz not null default now()
);
create unique index if not exists watak_nama_unik on public.watak (lower(nama));
create index if not exists watak_pemilik on public.watak (pemilik);
alter table public.watak enable row level security;
create policy "baca sendiri" on public.watak for select to authenticated using (pemilik = auth.uid());
create policy "cipta sendiri" on public.watak for insert to authenticated
  with check (pemilik = auth.uid() and (select count(*) from public.watak w where w.pemilik = auth.uid()) < 3);
create policy "kemas sendiri" on public.watak for update to authenticated using (pemilik = auth.uid()) with check (pemilik = auth.uid());
create policy "padam sendiri" on public.watak for delete to authenticated using (pemilik = auth.uid());
-- Projek Supabase baru tidak beri kebenaran jadual secara automatik:
grant select, insert, update, delete on public.watak to authenticated;

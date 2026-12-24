-- ============================================================
-- Sovereign: Pusaka: server menolak versi client yang lama
-- Jalankan di Supabase > SQL Editor. Selamat dijalankan berulang kali.
-- Tidak membaca, mengubah atau memadam sebarang data watak.
-- Selepas dijalankan TIADA sesiapa ditolak lagi. Penolakan bermula hanya selepas LANGKAH 2 atau 3 di bawah.
-- ============================================================
begin;

-- Versi minimum. Jadual ini hanya boleh dibaca dan diubah oleh pemilik projek di papan pemuka Supabase.
create table if not exists public.versi_client (
  app text primary key,
  versi_min bigint not null default 0,
  nota text
);
alter table public.versi_client enable row level security;
revoke all on public.versi_client from anon, authenticated;
insert into public.versi_client (app, versi_min, nota) values
  ('pusaka', 0, 'Game utama. Versi lebih rendah daripada nombor ini ditolak.'),
  ('tiada',  0, 'Client lama yang tidak menghantar versi. 0 = dibenarkan, 1 = ditolak.')
on conflict (app) do nothing;

-- Benar jika client disokong. Jika tidak, permintaan ditolak dengan HTTP 426 dan mesej VERSI_LAMA.
create or replace function public.versi_client_ok() returns boolean
language plpgsql stable security definer set search_path = '' as $$
declare
  h text := coalesce(nullif(current_setting('request.headers', true), '')::json ->> 'x-versi-game', '');
  a text := split_part(h, '/', 1);
  v text := split_part(h, '/', 2);
  m bigint;
begin
  if h !~ '^[a-z]{1,20}/[0-9]{1,15}$' then
    select versi_min into m from public.versi_client where app = 'tiada';
    if coalesce(m, 0) = 0 then return true; end if;
  else
    select versi_min into m from public.versi_client where app = a;
    if m is not null and v::bigint >= m then return true; end if;
  end if;
  raise sqlstate 'PT426' using message = 'VERSI_LAMA',
    detail = 'Versi game ini sudah tidak disokong. Sila kemas kini game.';
end $$;
revoke all on function public.versi_client_ok() from public;
grant execute on function public.versi_client_ok() to anon, authenticated;

-- Tambahan kepada peraturan sedia ada (restrictive), jadi peraturan "baca/cipta/kemas/padam sendiri" kekal seperti biasa.
drop policy if exists "versi client disokong" on public.watak;
create policy "versi client disokong" on public.watak as restrictive for all to authenticated
  using (public.versi_client_ok())
  with check (public.versi_client_ok()); -- tanpa (select ...): subquery di sini membuat peraturan "cipta sendiri" gagal dengan ralat recursion

commit;

-- ============================================================
-- LANGKAH 2: hanya SELEPAS APK/EXE baharu dipasang DAN Cronus Ujian 0.8 dipasang.
-- Menolak semua client lama yang tidak menghantar versi (Cronus Ujian 0.7 ke bawah juga berhenti berfungsi).
--   update public.versi_client set versi_min = 1 where app = 'tiada';
--
-- LANGKAH 3: apabila mahu mewajibkan satu versi game (nombor ada dalam Tetapan, tanpa titik).
--   update public.versi_client set versi_min = 202612240000 where app = 'pusaka';
--
-- BATALKAN PENOLAKAN serta-merta:
--   update public.versi_client set versi_min = 0;
--
-- BUANG SEMUANYA:
--   drop policy if exists "versi client disokong" on public.watak;
--   drop function if exists public.versi_client_ok();
--   drop table if exists public.versi_client;
-- ============================================================

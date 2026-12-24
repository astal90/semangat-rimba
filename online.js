// Sovereign: Pusaka: akaun, watak di awan, multiplayer dan PvP (Supabase).
// Fail ini dimuat selepas skrip utama game dan membalut beberapa fungsinya.
(function () {
  'use strict';
  const CFG = window.RIMBA_ONLINE || {};
  if (!CFG.url || !CFG.key || !window.supabase) { skrinMula(); MUATAN.tutup(); return; } // tiada server: main tanpa akaun

  const MAXW = 3, PVPK = 0.5;
  const sb = window.supabase.createClient(CFG.url, CFG.key, {
    auth: { persistSession: true, storageKey: 'rimba-auth' },
    // Server membaca versi client daripada kepala ini dan boleh menolak versi lama (alat/versi-client.sql).
    global: { fetch: (u, o = {}) => { const h = new Headers(o.headers); if (String(u).includes('/rest/v1/')) h.set('x-versi-game', 'pusaka/' + VERSI.kini); return fetch(u, { ...o, headers: h }); } },
    realtime: { params: { eventsPerSecond: 10 } }
  });
  const ONL = window.ONL = { sb, w: null, ch: null, zone: null, rem: new Map(), pvp: false, mode: '' };
  const now = () => performance.now() / 1000;
  const mk = (tag, cls, parent, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; if (parent) parent.append(e); return e; };

  // ---------- Gaya ----------
  const css = document.createElement('style');
  css.textContent = `
#akaun{position:fixed;inset:0;z-index:40;display:flex;overflow:auto;padding:12px;background:linear-gradient(#0d060000 45%,#0d0604cc),url(latar.jpg) center top/cover #1a0e0a}#akaun .kad.tanpaLogo{margin:auto auto 0;background:#2d1a33dd}@media(min-aspect-ratio:3/2) and (max-height:520px){#akaun .kad.tanpaLogo{margin:auto 0 auto auto;width:min(300px,38vw)}}#akaun h1 img{display:block;margin:0 auto 6px;width:150px;height:auto;filter:drop-shadow(0 4px 10px #000a)}
#akaun[hidden],#namaWatak[hidden]{display:none}
#cermin{position:fixed;inset:0;z-index:35;background:#0d0a1a33;display:flex;justify-content:center;align-items:flex-start;padding-top:60px}#cermin[hidden]{display:none}
#cermin .kad{width:min(420px,90vw);background:#2d1a33ee;border-radius:14px;padding:12px 16px;text-align:center;box-shadow:0 10px 30px #0008}#cermin p{margin:0 0 10px;font-size:15px}#cermin button{margin:2px 4px}#cermin .lain{background:none;color:var(--dim);text-decoration:underline}
@media(max-height:520px){#cermin{padding-top:30px}#cermin p{font-size:13px;margin-bottom:6px}#cermin button{min-height:32px;font-size:13px}}
#akaun .kad{margin:auto;width:min(420px,100%);background:#2d1a33e8;border-radius:18px;padding:20px;box-shadow:0 18px 50px #0009;text-align:center}
#akaun h1{font:400 clamp(30px,7vw,48px)/1 Chango,"Baloo 2",sans-serif;color:#fff4e0;text-shadow:0 3px 0 #8c2f4b;margin-bottom:14px}
#akaun h2{color:var(--gold);font-size:22px;margin:4px 0 12px}
#akaun label{display:block;text-align:left;font-size:15px;color:var(--dim);margin:10px 0 4px}
#akaun input,#namaWatak input,#sembang input{width:100%;font:600 17px "Baloo 2",system-ui,sans-serif;padding:10px 12px;border-radius:10px;border:2px solid #5b3d62;background:#1a0f1f;color:var(--ink)}
#akaun input:focus,#namaWatak input:focus{outline:none;border-color:var(--gold)}
#akaun .tabs{display:flex;gap:6px;margin-bottom:6px}#akaun .tabs button{flex:1;background:var(--panel2);color:var(--ink)}#akaun .tabs button.on{background:var(--gold);color:#2d1a33}
#akaun .utama{width:100%;margin-top:16px;font-size:18px}
#akaun .lain{background:none;color:var(--dim);text-decoration:underline;font-weight:500;min-height:36px;padding:4px 6px}
#akaun .bahasa{display:block;margin:2px auto 0}#akaun .bawah{display:flex;flex-wrap:wrap;justify-content:center;gap:0 12px;margin-top:6px}
#akaun .ralat.baik{color:#9ff0b0}
#akaun .ralat{color:#ff9d8a;min-height:1.3em;margin-top:10px;font-size:15px}
#akaun .watak{display:flex;align-items:center;gap:10px;background:var(--panel2);border-radius:12px;padding:10px 12px;margin:8px 0;text-align:left}
#akaun .watak div{flex:1;min-width:0}#akaun .watak b{display:block;color:var(--gold);font-size:18px;overflow:hidden;text-overflow:ellipsis}#akaun .watak small{color:var(--dim)}
#akaun .watak .padam{background:#5b2a35;color:#ffd0c8;font-size:14px;padding:6px 10px}
#namaWatak{width:min(420px,100%);margin:0 auto 12px;text-align:left}#namaWatak label{font-size:16px;color:var(--gold)}
#namaWatak .baris{display:flex;gap:8px;margin-top:4px}#namaWatak button{background:var(--panel2);color:var(--ink)}
#namaWatak .ralat{color:#ff9d8a;min-height:1.2em;font-size:15px;margin-top:4px;text-shadow:0 1px 3px #000}
#onl{position:fixed;left:10px;bottom:150px;width:min(330px,calc(100vw - 20px));z-index:6;pointer-events:none}
#onl .atas{display:flex;gap:6px;align-items:center;pointer-events:auto}
#onl .atas button{white-space:nowrap;background:#2d1a33e6;color:var(--ink);font-size:14px;padding:4px 10px;min-height:36px}
#onl .atas button.on{background:var(--red);color:#2d0b10}
#onl .bil{white-space:nowrap;font-size:13px;color:var(--dim);text-shadow:0 1px 3px #000}
#log{margin-bottom:6px;font-size:14px;line-height:1.35;text-shadow:0 1px 3px #000,0 0 2px #000;max-height:5.5em;overflow:hidden;display:flex;flex-direction:column;justify-content:flex-end;background:#170c1a66;border-radius:10px;padding:4px 8px}#log:empty{display:none}#onl.buka #log{max-height:160px;overflow:auto;justify-content:flex-start;pointer-events:auto}
#log p{margin:0;transition:opacity .6s}#log p.lama{opacity:0}#onl.buka #log p.lama{opacity:.85}#log b{color:var(--gold)}#log .sis{color:#9fe8ff}
#sembang{display:none;margin-bottom:6px;pointer-events:auto}#onl.buka #sembang{display:flex;gap:6px}#onl.buka #log{background:#170c1acc;border-radius:10px;padding:6px 8px}
#sembang input{padding:6px 10px;font-size:15px}#sembang button{white-space:nowrap;padding:4px 10px;min-height:36px}#sembang .siar{background:#e0803a;color:#2d0b10}
#log .siar{color:#ffcf6a;font-weight:700}
#siaran{position:fixed;left:50%;transform:translateX(-50%);top:44px;width:min(620px,70vw);height:30px;overflow:hidden;z-index:7;pointer-events:none;background:linear-gradient(90deg,#0000,#2d1a33dd 12%,#2d1a33dd 88%,#0000)}#siaran span{position:absolute;left:0;top:0;white-space:nowrap;line-height:30px;font-weight:700;font-size:16px;color:#ffd45e;text-shadow:0 1px 3px #000}
@media(max-height:520px){#siaran{top:34px;height:24px;width:min(460px,52vw)}#siaran span{line-height:24px;font-size:13px}}
@media(max-height:520px){#akaun{padding:6px}#akaun .kad{padding:10px 16px 8px;width:min(460px,100%)}#akaun h1{font-size:24px;margin-bottom:6px}#akaun h1 img{width:70px;margin:0 auto 2px}#akaun h2{font-size:18px;margin:0 0 6px}#akaun .tabs button{min-height:36px;padding:4px 8px}#akaun label{margin:4px 0 2px;font-size:13px}#akaun input{padding:5px 10px;font-size:15px}#akaun .utama{margin-top:8px;min-height:40px;padding:4px 10px}#akaun .ralat{margin-top:4px;font-size:13px;min-height:0}#akaun .watak{padding:6px 10px;margin:5px 0}#akaun .watak b{font-size:16px}#namaWatak{margin-bottom:6px}#namaWatak input{padding:5px 10px;font-size:15px}}
@media(max-height:520px){#onl{bottom:60px;left:6px;width:min(300px,40vw)}#onl .atas button{min-height:30px;font-size:12px;padding:2px 8px}#log{max-height:4.2em;font-size:12px}#onl.buka #log{max-height:110px}}
@media(max-width:760px) and (min-height:521px){#onl{bottom:190px;width:min(280px,calc(100vw - 20px))}#log{max-height:110px;font-size:13px}}
`;
  document.head.append(css);

  // ---------- Skrin akaun ----------
  const logoKad = () => { const h = mk('h1', '', kad), im = mk('img', '', h); im.src = 'logo.webp'; im.alt = 'Sovereign: Pusaka'; };
  const box = mk('div'); box.id = 'akaun'; document.body.append(box);
  const kad = mk('div', 'kad', box);
  let tab = 'masuk', emelAkhir = '';
  const SITE = CFG.site || 'https://astal90.github.io/semangat-rimba/';
  const ralatAuth = e => {
    const m = (e && (e.message || e.error_description || e.msg)) || String(e);
    if (/invalid login/i.test(m)) return 'E-mel atau kata laluan salah.';
    if (/already registered|already exists/i.test(m)) return 'E-mel ini sudah didaftarkan. Sila log masuk.';
    if (/not confirmed/i.test(m)) return 'E-mel belum disahkan. Buka e-mel daripada kami dan tekan pautan pengesahan.';
    if (/rate limit|too many|security purposes/i.test(m)) return 'Terlalu banyak cubaan. Tunggu sebentar dan cuba lagi.';
    if (/invalid.*email|email.*invalid|unable to validate/i.test(m)) return 'Alamat e-mel tidak sah.';
    if (/same.*password|different from the old/i.test(m)) return 'Kata laluan baru mesti berbeza daripada yang lama.';
    if (/password/i.test(m)) return 'Kata laluan mesti sekurang-kurangnya 6 aksara.';
    if (/fetch|network|failed/i.test(m)) return 'Tiada sambungan internet. Cuba lagi.';
    return m;
  };
  const emelOk = v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);

  // Bahasa boleh dipilih sebelum log masuk juga.
  function pilihBahasa() {
    const b = mk('button', 'lain bahasa', kad, BHS.kod === 'ms' ? 'English' : 'Bahasa Melayu'); b.dataset.asli = 1;
    b.onclick = () => { BHS.set(BHS.kod === 'ms' ? 'en' : 'ms'); b.textContent = BHS.kod === 'ms' ? 'English' : 'Bahasa Melayu'; };
  }
  function skrinMasuk(msg, ok) {
    $('start').hidden = true; MUATAN.tutup(); box.hidden = false; kad.innerHTML = '';
    kad.classList.add('tanpaLogo');
    if (tab === 'masuk' || tab === 'daftar') {
      const t = mk('div', 'tabs', kad);
      const b1 = mk('button', tab === 'masuk' ? 'on' : '', t, 'Log masuk'), b2 = mk('button', tab === 'daftar' ? 'on' : '', t, 'Daftar');
      b1.onclick = () => { tab = 'masuk'; skrinMasuk(); }; b2.onclick = () => { tab = 'daftar'; skrinMasuk(); };
    } else mk('h2', '', kad, tab === 'lupa' ? 'Lupa kata laluan' : 'Kata laluan baru');
    const f = mk('form', 'borang', kad);
    let u = null, p = null, p2 = null;
    if (tab !== 'baru') { mk('label', '', f, 'E-mel'); u = mk('input', '', f); u.type = 'email'; u.autocomplete = 'email'; u.value = emelAkhir; u.placeholder = 'nama@gmail.com'; }
    if (tab !== 'lupa') { mk('label', '', f, tab === 'baru' ? 'Kata laluan baru' : 'Kata laluan'); p = mk('input', '', f); p.type = 'password'; p.autocomplete = tab === 'masuk' ? 'current-password' : 'new-password'; }
    if (tab === 'daftar' || tab === 'baru') { mk('label', '', f, 'Ulang kata laluan'); p2 = mk('input', '', f); p2.type = 'password'; p2.autocomplete = 'new-password'; }
    const label = { masuk: 'Log masuk', daftar: 'Daftar akaun', lupa: 'Hantar e-mel reset', baru: 'Simpan kata laluan' }[tab];
    const go = mk('button', 'utama', f, label); go.type = 'submit';
    const er = mk('div', 'ralat' + (ok ? ' baik' : ''), f, msg || '');
    const bawah = mk('div', 'bawah', kad);
    if (tab === 'masuk') { const l = mk('button', 'lain', bawah, 'Lupa kata laluan?'); l.onclick = () => { emelAkhir = u.value.trim(); tab = 'lupa'; skrinMasuk(); }; }
    if (tab === 'lupa') { const l = mk('button', 'lain', bawah, 'Kembali ke log masuk'); l.onclick = () => { tab = 'masuk'; skrinMasuk(); }; }
    if (tab !== 'baru') { const off = mk('button', 'lain', bawah, 'Main tanpa akaun'); off.onclick = () => { box.hidden = true; ONL.mode = ''; skrinMula(); }; }
    pilihBahasa();
    let resend = null;
    const tunjukResend = em => {
      if (resend) return;
      resend = mk('button', 'lain', bawah, 'Hantar semula e-mel pengesahan');
      resend.onclick = async () => {
        resend.disabled = true;
        const { error } = await sb.auth.resend({ type: 'signup', email: em, options: { emailRedirectTo: SITE } });
        er.className = 'ralat' + (error ? '' : ' baik'); er.textContent = error ? ralatAuth(error) : 'E-mel pengesahan dihantar semula ke ' + em + '.';
        setTimeout(() => { resend.disabled = false; }, 30000);
      };
    };
    f.onsubmit = async ev => {
      ev.preventDefault(); er.className = 'ralat'; er.textContent = '';
      const em = u ? u.value.trim().toLowerCase() : '';
      if (u && !emelOk(em)) { er.textContent = 'Masukkan alamat e-mel yang betul.'; return; }
      if (p && p.value.length < 6) { er.textContent = 'Kata laluan mesti sekurang-kurangnya 6 aksara.'; return; }
      if (p2 && p2.value !== p.value) { er.textContent = 'Kata laluan tidak sama.'; return; }
      if (u) emelAkhir = em;
      go.disabled = true; go.textContent = 'Sebentar...';
      try {
        if (tab === 'lupa') {
          const { error } = await sb.auth.resetPasswordForEmail(em, { redirectTo: SITE });
          if (error) throw error;
          tab = 'masuk'; return skrinMasuk('Jika e-mel ini berdaftar, pautan reset kata laluan sudah dihantar. Semak peti masuk (dan folder Spam).', 1);
        }
        if (tab === 'baru') {
          const { error } = await sb.auth.updateUser({ password: p.value });
          if (error) throw error;
          tab = 'masuk'; toast('Kata laluan baru disimpan.'); return skrinWatak();
        }
        const r = tab === 'daftar'
          ? await sb.auth.signUp({ email: em, password: p.value, options: { emailRedirectTo: SITE } })
          : await sb.auth.signInWithPassword({ email: em, password: p.value });
        if (r.error) throw r.error;
        if (!r.data.session) { tab = 'masuk'; return skrinMasuk('Akaun didaftarkan! Kami sudah hantar e-mel pengesahan ke ' + em + '. Tekan pautan dalam e-mel itu, kemudian log masuk di sini.', 1); }
        await skrinWatak();
      } catch (e) {
        er.textContent = ralatAuth(e); go.disabled = false; go.textContent = label;
        if (/not confirmed/i.test(e && e.message || '')) tunjukResend(em);
      }
    };
    setTimeout(() => (u && !u.value ? u : p || u).focus(), 50);
  }
  sb.auth.onAuthStateChange(ev => { if (ev === 'PASSWORD_RECOVERY') { tab = 'baru'; skrinMasuk('Masukkan kata laluan baru anda.', 1); } });

  const kelas = d => (CLS[d.cls] ? CLS[d.cls].n : d.cls) + ', ' + (d.sex === 'p' ? 'Perempuan' : 'Lelaki') + ', tahap ' + (d.lv || 1);

  // ---------- Versi client ----------
  // Server menolak versi lama dengan kod PT426. Fungsi itu mungkin belum dipasang, jadi ralat lain di sini tidak menghalang.
  const versiLama = e => !!e && (e.code === 'PT426' || /VERSI_LAMA/.test(e.message || ''));
  async function versiBoleh() {
    if (VERSI.baru) return false;
    try { const { error } = await had(sb.rpc('versi_client_ok'), 8000); return !versiLama(error); } catch (e) { return true; }
  }
  function skrinVersi() {
    $('start').hidden = true; MUATAN.tutup(); box.hidden = false; kad.innerHTML = ''; kad.classList.add('tanpaLogo');
    mk('h2', '', kad, 'Kemas kini diperlukan');
    const p = mk('p', '', kad, 'Versi game ini sudah tidak disokong. Kemas kini dahulu untuk teruskan. Watak anda selamat.');
    const b = mk('button', 'utama', kad, 'Kemas kini sekarang');
    b.onclick = async () => { b.disabled = true; if (!await mulaKemas()) { p.textContent = 'Tutup dan buka semula game untuk memuat turun versi baharu.'; b.disabled = false; } };
  }
  // Janji dengan had masa, supaya sambungan yang tergantung tidak mengunci skrin.
  const had = (j, ms) => Promise.race([j, new Promise((_, no) => setTimeout(() => no(new Error('network')), ms))]);

  async function skrinWatak(msg) {
    const s = (await sb.auth.getSession()).data.session;
    if (!s) return skrinMasuk();
    if (!await versiBoleh()) return skrinVersi();
    $('start').hidden = true; box.hidden = false; kad.innerHTML = '';
    kad.classList.add('tanpaLogo');
    ONL.user = s.user;
    const akaun = s.user.email || '';
    mk('h2', '', kad, 'Pilih watak');
    const er = mk('div', 'ralat');
    const senarai = mk('div', '', kad, 'Memuatkan...');
    const { data, error } = await had(sb.from('watak').select('id,nama,data,dikemas').order('dikemas', { ascending: false }), 15000).catch(e => ({ error: e }));
    if (versiLama(error)) return skrinVersi();
    MUATAN.tutup(); senarai.textContent = '';
    if (error) { er.textContent = 'Tak dapat baca watak. Semak internet anda.'; console.warn(error); const c = mk('button', 'utama', kad, 'Cuba Semula'); c.onclick = () => skrinWatak(); }
    const rows = data || [];
    for (const w of rows) {
      const loc = bacaLokal(w.id); if (loc && (loc._t || 0) > (w.data._t || 0)) w.data = loc;
      const r = mk('div', 'watak', senarai), info = mk('div', '', r);
      r.dataset.id = w.id; mk('b', '', info, w.nama); mk('small', '', info, kelas(w.data));
      const pd = mk('button', 'padam', r, 'Padam');
      pd.onclick = async () => {
        if (pd.dataset.pasti !== '1') { pd.dataset.pasti = '1'; pd.textContent = 'Pasti?'; return; }
        pd.disabled = true;
        const { error } = await sb.from('watak').delete().eq('id', w.id);
        if (error) { er.textContent = error.message; return; }
        try { localStorage.removeItem('rimba-w-' + w.id); } catch (e) {}
        skrinWatak();
      };
      const m = mk('button', '', r, 'Main'); m.onclick = () => mainWatak(w);
    }
    if (!error && !rows.length) mk('p', '', senarai, 'Belum ada watak. Cipta yang pertama!');
    if (rows.length < MAXW && !error) { const c = mk('button', 'utama', kad, '+ Cipta watak baharu'); c.onclick = skrinCipta; }
    er.textContent = msg || er.textContent; kad.append(er);
    const lk = mk('button', 'lain', kad, 'Log keluar (' + akaun + ')');
    lk.onclick = async () => { await sb.auth.signOut(); skrinMasuk(); };
    pilihBahasa();
  }

  // Cipta watak: guna skrin pilih kelas asal, tambah kotak nama.
  let namaBox = null, namaIn = null, namaEr = null, sibuk = false;
  function skrinCipta() {
    box.hidden = true; ONL.mode = 'cipta'; old = null; sure = null; skrinMula(1);
    if (!namaBox) {
      namaBox = mk('div'); namaBox.id = 'namaWatak';
      mk('label', '', namaBox, 'Nama watak');
      const b = mk('div', 'baris', namaBox);
      namaIn = mk('input', '', b); namaIn.maxLength = 14; namaIn.placeholder = '3 hingga 14 aksara';
      const bk = mk('button', '', b, 'Kembali'); bk.onclick = () => { if (sibuk) return; ONL.mode = ''; skrinWatak(); };
      namaEr = mk('div', 'ralat', namaBox, 'Pilih jantina, tulis nama, kemudian tekan kelas.');
      $('sexes').before(namaBox);
    }
    namaBox.hidden = false; namaIn.value = ''; try { DRAWS.forEach(f => f()); } catch (e) {} setTimeout(() => namaIn.focus(), 50);
  }

  async function cipta(s) {
    const nama = namaIn.value.trim().replace(/\s+/g, ' ');
    if (!/^[A-Za-z0-9_ ]{3,14}$/.test(nama)) { namaEr.textContent = 'Nama 3 hingga 14 aksara: huruf, nombor, ruang atau _.'; namaIn.focus(); return; }
    if (sibuk) return; sibuk = true; // satu tekanan = satu watak
    namaEr.textContent = 'Mencipta watak...';
    const data = { ...s, _t: Date.now() };
    const { data: row, error } = await sb.from('watak').insert({ nama, data }).select('id,nama,data').single();
    sibuk = false;
    if (error) {
      if (versiLama(error)) return skrinVersi();
      namaEr.textContent = error.code === '23505' ? 'Nama "' + nama + '" sudah digunakan pemain lain.' :
        /row-level|policy/i.test(error.message) ? 'Had ' + MAXW + ' watak untuk satu akaun.' : 'Gagal: ' + error.message;
      return;
    }
    namaBox.hidden = true; ONL.mode = '';
    mainWatak(row);
  }

  function bacaLokal(id) { try { return JSON.parse(localStorage.getItem('rimba-w-' + id)); } catch (e) { return null; } }

  // Main: hanya skrin memuatkan, kemudian terus ke dunia. Watak dibaca semula dari server mengikut ID yang dipilih.
  // Skrin jantina dan kelas tidak pernah dibuka di sini, dan begin() ditutup (ONL.memuat) supaya tiada watak baharu boleh menimpa watak ini.
  async function mainWatak(w) {
    if (ONL.memuat || playing) return;
    ONL.memuat = true; ONL.mode = '';
    MUATAN.mula('Menyambung ke Server'); $('start').hidden = true; box.hidden = true;
    if (namaBox) namaBox.hidden = true;
    let d = null;
    try {
      if (!await versiBoleh()) { ONL.memuat = false; return skrinVersi(); }
      MUATAN.maju(.06);
      const { data: row, error } = await had(sb.from('watak').select('id,nama,data').eq('id', w.id).maybeSingle(), 15000);
      if (versiLama(error)) { ONL.memuat = false; return skrinVersi(); }
      if (error) throw error;
      if (!row || row.id !== w.id) throw new Error('tiada');
      const loc = bacaLokal(row.id); d = loc && (loc._t || 0) > (row.data._t || 0) ? loc : row.data;
      if (!d || !CLS[d.cls]) throw new Error('rosak');
      MUATAN.maju(.14);
      // Kalau watak ini sedang dibuka di peranti lain, peranti itu menyerahkan keadaan terkininya dan menjadi cermin.
      ONL.w = { id: row.id, nama: row.nama };
      await sertaiWatak(row.id); MUATAN.maju(.22);
      d = await mohon() || d; MUATAN.maju(.3);
    } catch (e) {
      console.warn(e); ONL.memuat = false; ONL.w = null;
      if (wch) { sb.removeChannel(wch); wch = null; wchOk = false; }
      return skrinWatak(e.message === 'rosak' || e.message === 'tiada' ? 'Data watak ini tak dapat dibaca. Tiada apa-apa diubah.' : 'Tak dapat menyambung ke server. Cuba lagi.');
    }
    ONL.aktif = true;
    try { await masukDunia(d); } catch (e) {
      console.error(e); playing = false; jeda = false; ONL.memuat = false; ONL.w = null; // jangan simpan keadaan separuh siap
      return skrinWatak('Data watak ini tak dapat dibaca. Tiada apa-apa diubah.');
    }
    ONL.memuat = false;
    simpanAwan(true);
    panelOnline(); sertaiDunia();
    toast('Selamat datang, ' + ONL.w.nama + '!');
  }

  // Bina watak dan peta di belakang skrin memuatkan. Dunia dijeda sehingga semua gambar siap.
  async function masukDunia(d) {
    MUATAN.teks('Memuatkan Watak'); await new Promise(r => setTimeout(r, 30)); // beri skrin peluang melukis status
    jeda = true; _begin(d); hud(); MUATAN.maju(.4); MUATAN.teks('Memuatkan Peta');
    await petaSedia(q => MUATAN.maju(.4 + q * .6), () => MUATAN.gagal('Sambungan perlahan. Peta masih dimuatkan.', 'Cuba Semula', () => { save(); location.reload(); }));
    jeda = false; MUATAN.tutup();
  }

  // ---------- Satu watak, banyak peranti ----------
  // Hanya satu peranti mengawal watak pada satu masa. Peranti yang baru membuka watak mengambil alih;
  // peranti lama menyerahkan keadaan terkini dan menjadi cermin yang menunjukkan pergerakan yang sama.
  // Cermin tidak menyimpan apa-apa, jadi emas dan barang tidak boleh berganda.
  const SID = Math.random().toString(36).slice(2, 10);
  ONL.aktif = true;
  let wch = null, wchOk = false, tungguSerah = null, cerminEl = null;
  function sertaiWatak(id) {
    return new Promise(res => {
      if (wch) { sb.removeChannel(wch); wch = null; wchOk = false; }
      const ch = wch = sb.channel('rimba:w:' + id, { config: { broadcast: { self: false }, presence: { key: SID } } });
      ch.on('broadcast', { event: 'mohon' }, ({ payload: p }) => { if (p.sid !== SID && ONL.aktif && ONL.w && playing) serahkan(p.sid); });
      ch.on('broadcast', { event: 'serah' }, ({ payload: p }) => { if (p.to === SID && tungguSerah) tungguSerah(p.data); });
      ch.on('broadcast', { event: 'cermin' }, ({ payload: p }) => { if (!ONL.aktif && playing) ikutCermin(p); });
      let siap = false; const fin = () => { if (!siap) { siap = true; res(); } };
      ch.subscribe(st => { if (st === 'SUBSCRIBED' && wch === ch) { wchOk = true; ch.track({ t: Date.now() }); fin(); } });
      setTimeout(fin, 5000);
    });
  }
  function mohon() {
    return new Promise(res => {
      if (!wch || !wchOk) return res(null);
      const lain = Object.keys(wch.presenceState()).some(k => k !== SID);
      const t = setTimeout(() => { tungguSerah = null; res(null); }, lain ? 3500 : 1500);
      tungguSerah = d => { clearTimeout(t); tungguSerah = null; res(d && d.cls ? d : null); };
      wch.send({ type: 'broadcast', event: 'mohon', payload: { sid: SID } });
    });
  }
  async function serahkan(to) {
    save();
    const data = ONL.data || snap();
    jadiCermin();
    wch.send({ type: 'broadcast', event: 'serah', payload: { to, data } });
    try { await sb.from('watak').update({ data, dikemas: new Date().toISOString() }).eq('id', ONL.w.id); } catch (e) {}
  }
  function jadiCermin() {
    ONL.aktif = false; auto = false; P.path = []; P.target = null;
    if (ONL.ch && ONL.joined) try { ONL.ch.untrack(); } catch (e) {}
    if (!cerminEl) {
      cerminEl = mk('div'); cerminEl.id = 'cermin'; document.body.append(cerminEl);
      const k = mk('div', 'kad', cerminEl);
      mk('p', '', k, 'Watak ini sedang dimainkan di peranti lain. Di sini anda nampak pergerakannya, tetapi tak boleh mengawalnya.');
      const b = mk('button', '', k, 'Main di peranti ini'); b.onclick = ambilSemula;
      const t = mk('button', 'lain', k, 'Tukar watak'); t.onclick = () => location.reload();
    }
    cerminEl.hidden = false; cerminEl.querySelector('button').disabled = false;
  }
  async function ambilSemula() {
    const b = cerminEl.querySelector('button'); b.disabled = true;
    let d = await mohon();
    if (!d) { try { const { data } = await sb.from('watak').select('data').eq('id', ONL.w.id).single(); d = data && data.data; } catch (e) {} }
    if (!d) { b.disabled = false; toast('Tak dapat mengambil alih. Cuba lagi.'); return; }
    cerminEl.hidden = true; ONL.aktif = true;
    if (ONL.ch) { sb.removeChannel(ONL.ch); ONL.ch = null; ONL.zone = null; }
    _begin(d);
    toast('Anda mengawal watak ini di peranti ini.');
  }
  // Peranti cermin mengikut apa yang peranti aktif buat.
  function ikutCermin(p) {
    if (p.ev === 'g') {
      if (p.z && p.z !== z && Z[p.z]) enter(p.z, p.x - .5, p.y - .5);
      const pts = [];
      for (let i = 0; i + 1 < (p.p || []).length; i += 2) pts.push({ x: p.p[i], y: p.p[i + 1] });
      if (Math.hypot(p.x - P.x, p.y - P.y) > 3 || !pts.length) { if (!pts.length && Math.hypot(p.x - P.x, p.y - P.y) < 3) pts.push({ x: p.x, y: p.y }); else { P.x = p.x; P.y = p.y; } }
      P.path = pts; P.jmp = null;
      P.ride = MT[p.r] ? 1 : 0; if (P.ride) P.mount = p.r;
      if (p.d && !P.dead) { P.dead = 1; P.deadT = 0; } else if (!p.d && P.dead) { P.dead = 0; deadUI && deadUI(0); }
      if (p.lv) { P.lv = p.lv; P.xp = p.xp; P.gold = p.gold; P.hp = p.hp; P.mp = p.mp; }
    } else if (p.ev === 'a') { P.an = 1; P.aim = { x: p.x, y: p.y }; pukulJauh(P, p); }
    else if (p.ev === 'sk') skillJauh(P, p, SKV);
    else if (p.ev === 'j') { P.path = []; P.jmp = { x0: P.x, y0: P.y, x1: p.x1, y1: p.y1, t: 0, l: p.l, h: p.h }; }
  }
  const _harm = harm;
  harm = function (d) { if (ONL.w && !ONL.aktif) return; return _harm(d); };

  // ---------- Balut fungsi game ----------
  const _begin = begin;
  begin = function (s) {
    if (ONL.mode === 'cipta') return void cipta(s);
    if (ONL.memuat || ONL.w || playing) return; // watak akaun hanya dibuka oleh mainWatak
    ONL.memuat = true; MUATAN.mula('Memuatkan Watak');
    masukDunia(s).finally(() => { ONL.memuat = false; });
  };

  const _save = save;
  let lastCloud = 0, cloudBusy = false;
  save = function () {
    if (!ONL.w) return _save();
    if (!ONL.aktif) return; // cermin: peranti lain yang menyimpan
    const s = snap(); if (!s) return;
    s._t = Date.now(); ONL.data = s;
    try { localStorage.setItem('rimba-w-' + ONL.w.id, JSON.stringify(s)); } catch (e) {}
    simpanAwan(false);
  };
  async function simpanAwan(force) {
    if (!ONL.w || !ONL.aktif || cloudBusy) return;
    if (!force && now() - lastCloud < 20) return;
    const s = ONL.data || snap(); if (!s) return;
    cloudBusy = true; lastCloud = now();
    try { const { error } = await sb.from('watak').update({ data: s, dikemas: new Date().toISOString() }).eq('id', ONL.w.id); if (versiLama(error)) { jeda = true; skrinVersi(); } } catch (e) {}
    cloudBusy = false;
  }
  document.addEventListener('visibilitychange', () => { if (document.hidden && ONL.w) { save(); simpanAwan(true); } });

  const _hud = hud;
  hud = function () {
    _hud();
    if (!ONL.w) return;
    $('mname').textContent = ONL.w.nama;
    for (const q of ONL.rem.values()) petaTitik(q.x, q.y, q.pv && ONL.pvp ? '#ff5a48' : '#6fc7ff', 6.5);
  };

  const _enter = enter;
  enter = function (id, x, y) {
    const r = _enter(id, x, y);
    if (ONL.w && playing) sertaiZon(id);
    return r;
  };

  // ---------- Rangkaian ----------
  const S = { dest: '', last: 0, mv: 0, ride: '', dead: 0, hp: 100, lastA: 0, want: 0, meta: '', metaT: 0 };
  function send(ev, payload) {
    if (!ONL.aktif) return;
    if (ONL.ch && ONL.joined) ONL.ch.send({ type: 'broadcast', event: ev, payload });
    if (wch && wchOk && (ev === 'a' || ev === 'sk' || ev === 'j')) wch.send({ type: 'broadcast', event: 'cermin', payload: { ev, ...payload } });
  }
  // Semua yang pemain lain perlu lukis: rupa, pet yang dipanggil, gabung, pet kutip barang.
  function meta() {
    return {
      n: ONL.w.nama, lv: P.lv, c: P.cls, o: look(), pv: ONL.pvp ? 1 : 0,
      // Kunci lama (pt, mg, kp) dihantar kosong supaya versi lama yang masih terbuka tak cuba melukis model yang ia tak kenal.
      pt: [], mg: '', kp: '',
      pr: pets.filter(q => P.merge?.d !== q.d).map(q => [q.d.k, stage(q.d), q.d.u, namaPet(q.d), bintang(q.d)]),
      gb: P.merge ? P.merge.d.u : '', pk: KUTIP[P.kutip] && !P.dead ? P.kutip : ''
    };
  }

  function sertaiZon(id) {
    if (ONL.zone === id && ONL.ch) return;
    if (ONL.ch) { sb.removeChannel(ONL.ch); ONL.ch = null; }
    for (const q of ONL.rem.values()) buang(q);
    ONL.rem.clear(); ONL.zone = id; ONL.joined = false;
    const ch = ONL.ch = sb.channel('rimba:' + id, { config: { broadcast: { self: false }, presence: { key: ONL.w.id } } });
    ch.on('presence', { event: 'sync' }, () => {
      const st = ch.presenceState(), ada = new Set();
      for (const k in st) {
        if (k === ONL.w.id) continue;
        const m = st[k][st[k].length - 1]; if (!m) continue;
        ada.add(k); let q = ONL.rem.get(k);
        if (!q) { q = { rp: k, k: 'pemain', x: m.x || 23.5, y: m.y || 24.5, path: [], spd: 3.5, h: 100, hp: 100, max: 100, an: 0, t: Math.random() * 9, ride: '', dead: 0 }; ONL.rem.set(k, q); }
        q.n = m.n; q.lv = m.lv; q.c = m.c; q.o = m.o; q.pv = m.pv; q.pt = (m.pr || []).filter(v => PET[v[0]]); q.mg = m.gb || ''; q.kp = m.pk || '';
      }
      for (const [k, q] of ONL.rem) if (!ada.has(k)) { buang(q); ONL.rem.delete(k); }
      bilangan();
    });
    ch.on('presence', { event: 'join' }, ({ key }) => { if (key !== ONL.w.id) { S.want = now() + 0.6; setTimeout(() => { for (const d of drops) if (d.own === ONL.w.id && !d.off) send('d', dropMsg(d)); }, 900); } });
    ch.on('broadcast', { event: 'g' }, ({ payload: p }) => terimaGerak(p));
    ch.on('broadcast', { event: 'd' }, ({ payload: p }) => terimaDrop(p));
    ch.on('broadcast', { event: 'ambil' }, ({ payload: p }) => { for (const d of drops) if (d.id === p.id) { d.off = 1; if (P.loot === d) { P.loot = null; toast(p.n + ' sudah kutip barang itu'); } } });
    ch.on('broadcast', { event: 'a' }, ({ payload: p }) => { const q = ONL.rem.get(p.i); if (q) pukulJauh(q, p); });
    ch.on('broadcast', { event: 'sk' }, ({ payload: p }) => { const q = ONL.rem.get(p.i); if (q) skillJauh(q, p, q.skv || (q.skv = [])); });
    ch.on('broadcast', { event: 'j' }, ({ payload: p }) => { const q = ONL.rem.get(p.i); if (q) { q.jmp = { x0: q.x, y0: q.y, x1: p.x1, y1: p.y1, t: 0, l: p.l, h: p.h }; q.path = []; } });
    ch.on('broadcast', { event: 'h' }, ({ payload: p }) => terimaPukul(p));
    ch.on('broadcast', { event: 'k' }, ({ payload: p }) => logMsg(null, p.k + ' menumbangkan ' + p.v + '!', 'sis'));
    ch.on('broadcast', { event: 'c' }, ({ payload: p }) => logMsg(String(p.n).slice(0, 14), String(p.t).slice(0, 120)));
    ch.subscribe(st => {
      if (st === 'SUBSCRIBED' && ONL.ch === ch) {
        ONL.joined = true; S.meta = JSON.stringify(meta());
        if (ONL.aktif) ch.track({ ...meta(), x: +P.x.toFixed(1), y: +P.y.toFixed(1) });
        S.want = now() + 0.3;
        logMsg(null, 'Anda masuk ' + Z[id].n + '.', 'sis');
      }
    });
  }

  function terimaGerak(p) {
    const q = ONL.rem.get(p.i); if (!q) return;
    const pts = [];
    for (let i = 0; i + 1 < (p.p || []).length; i += 2) pts.push({ x: p.p[i], y: p.p[i + 1] });
    if (Math.hypot(p.x - q.x, p.y - q.y) > 4) { q.x = p.x; q.y = p.y; if (q.r) { q.r.px = q.x; q.r.py = q.y; } }
    else pts.unshift({ x: p.x, y: p.y });
    q.path = pts; q.spd = p.s || 3.5; q.ride = p.r || ''; q.h = q.hp = p.h ?? 100;
    if (p.d && !q.dead) q.deadT = 0;
    q.dead = p.d ? 1 : 0;
  }

  function pvpOk(q) {
    if (!q || !ONL.pvp || !q.pv || q.dead || P.dead) return false;
    if (Z[z].aman) return false;
    return true;
  }

  function terimaPukul(p) {
    if (p.to !== ONL.w.id || P.dead || !ONL.pvp || Z[z].aman) return;
    harm(p.d);
    const q = ONL.rem.get(p.i); if (q && !P.target && !auto) P.target = q; // balas serangan
    S.want = now();
    if (P.dead) {
      send('k', { k: p.n, v: ONL.w.nama });
      logMsg(null, 'Anda ditumbangkan oleh ' + p.n + '.', 'sis');
    }
  }

  function sendGerak() {
    const pts = [];
    for (const n of P.path.slice(0, 20)) pts.push(+n.x.toFixed(1), +n.y.toFixed(1));
    const g = { i: ONL.w.id, x: +P.x.toFixed(2), y: +P.y.toFixed(2), p: pts, s: +stats().spd.toFixed(2), r: P.ride ? P.mount : '', d: P.dead ? 1 : 0, h: S.hp };
    send('g', g);
    if (wch && wchOk) wch.send({ type: 'broadcast', event: 'cermin', payload: { ev: 'g', ...g, z, hp: Math.round(P.hp), mp: Math.round(P.mp), gold: P.gold, lv: P.lv, xp: P.xp } });
    S.last = now(); S.want = 0;
  }

  // ---------- Barang jatuh dikongsi ----------
  const MILIK = 120; let dropN = 0;
  const masa = s => { s = Math.max(0, Math.ceil(s)); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
  const dropMsg = d => ({ id: d.id, x: +d.x.toFixed(2), y: +d.y.toFixed(2), g: d.g, i: d.i, t: +d.t.toFixed(1), o: d.own, n: d.ownN });
  function umumDrop() {
    if (!ONL.aktif) return;
    for (const d of drops) if (!d.id && !d.off) {
      d.id = ONL.w.id.slice(0, 8) + '-' + (++dropN) + '-' + Math.random().toString(36).slice(2, 6);
      d.own = ONL.w.id; d.ownN = ONL.w.nama;
      send('d', dropMsg(d));
    }
  }
  function terimaDrop(p) {
    if (!p.id || drops.some(d => d.id === p.id) || (p.t || 0) >= 180) return;
    if (!p.g && !p.i) return;
    drops.push({ id: p.id, x: p.x, y: p.y, g: p.g, i: p.i, t: Math.max(.5, p.t || 0), own: p.o, ownN: p.n, rem: 1 });
  }
  window.dropOk = d => {
    if (!d.own || !ONL.w || d.own === ONL.w.id || d.t >= MILIK) return true;
    return false;
  };
  window.dropAmbil = d => { if (d.id && ONL.w) send('ambil', { id: d.id, n: ONL.w.nama }); };

  function tick() {
    if (!ONL.joined || !P) return;
    umumDrop();
    const t = now(), d = P.path.length ? P.path[P.path.length - 1] : null;
    const dest = d ? d.x.toFixed(1) + ',' + d.y.toFixed(1) : '', ride = P.ride ? P.mount : '', dead = P.dead ? 1 : 0;
    const hp = Math.round(Math.max(0, P.hp) / stats().hp * 100);
    let need = S.want && t >= S.want;
    if (dest !== S.dest) need = true;
    if (P.mv && !d && t - S.last > 0.5) need = true;
    if (P.mv && t - S.last > 3) need = true;
    if (!P.mv && S.mv) need = true;
    if (ride !== S.ride || dead !== S.dead) need = true;
    if (Math.abs(hp - S.hp) >= 8) need = true;
    if (need && t - S.last >= 0.3) { S.dest = dest; S.mv = P.mv; S.ride = ride; S.dead = dead; S.hp = hp; sendGerak(); }
    if (P.an > 0.9 && t - S.lastA > 0.35 && !S.sk) { const a = P.aim || P.target; if (a) { S.lastA = t; send('a', { i: ONL.w.id, c: P.cls, k: P.cls === 'pendekar' && P.eq.senjata?.r > 1 ? RAR[P.eq.senjata.r][1] : '', x: +a.x.toFixed(1), y: +a.y.toFixed(1) }); } }
    S.sk = false;
    if (P.jmp && P.jmp !== S.jmp) { S.jmp = P.jmp; send('j', { i: ONL.w.id, x1: +P.jmp.x1.toFixed(2), y1: +P.jmp.y1.toFixed(2), l: +P.jmp.l.toFixed(3), h: P.jmp.h }); }
    if (t - S.metaT > 2) {
      S.metaT = t; const m = JSON.stringify(meta());
      if (m !== S.meta) { S.meta = m; ONL.ch.track({ ...meta(), x: +P.x.toFixed(1), y: +P.y.toFixed(1) }); }
    }
  }

  const _update = update;
  update = function (dt) {
    if (ONL.w && !ONL.aktif) { click = null; for (const k in keys) delete keys[k]; auto = false; P.target = null; P.talk = null; P.loot = null; goal = null; try { if (joy) { joy.on = false; joy.x = joy.y = 0; } } catch (e) {} }
    _update(dt);
    if (ONL.w) { if (ONL.aktif) tick(); gerakJauh(dt); }
  };

  function gerakJauh(dt) {
    for (const q of ONL.rem.values()) {
      q.t += dt; q.an = Math.max(0, q.an - dt * 3.6); q.mv = 0;
      if (q.buff && (q.buffT -= dt) <= 0) q.buff = null;
      if (q.dead) { q.deadT = (q.deadT || 0) + dt; continue; }
      if (q.jmp) {
        const j = q.jmp; j.t += dt; const k = Math.min(1, j.t / j.l);
        q.x = j.x0 + (j.x1 - j.x0) * k; q.y = j.y0 + (j.y1 - j.y0) * k;
        if (k >= 1) q.jmp = null;
        continue;
      }
      let go = q.spd * dt;
      while (q.path.length && go > 0) {
        const n = q.path[0], dx = n.x - q.x, dy = n.y - q.y, l = Math.hypot(dx, dy);
        if (l <= go) { q.x = n.x; q.y = n.y; q.path.shift(); go -= l; } else { q.x += dx / l * go; q.y += dy / l * go; go = 0; }
        q.mv = 1;
      }
    }
  }

  // ---------- Lukis pemain lain ----------
  function buang(q) {
    if (q.r) SC.remove(q.r.o); if (q.m) SC.remove(q.m.o);
    for (const v of q.skv || []) SC.remove(v.L.o);
    q.skv = []; q.buff = null;
    q.r = q.m = null;
    if (P && P.target === q) P.target = null;
    q.dead = 1;
  }

  // Dipanggil dari dalam render() selepas pemain sendiri dilukis.
  window.lukisJauh = function (dt) {
    if (!ONL.w) return;
    const keep = RIDE_LEG;
    for (const q of ONL.rem.values()) { lukis(q, dt); lukisPet(q, dt); }
    RIDE_LEG = keep;
  };
  window.fxJauh = function (dt, put) {
    if (!ONL.w) return;
    for (const q of ONL.rem.values()) {
      if (!q.r || !q.r.o.visible) { for (const v of q.skv || []) v.L.o.visible = false; continue; }
      if ((q.skv && q.skv.length) || q.buff) { for (const v of q.skv || []) v.L.o.visible = true; skUpdate(q.r, dt, put, q, q.skv || (q.skv = [])); }
    }
  };

  // Pet yang mengikut pemain lain: pet lawan (paling banyak tiga) dan pet kutip barang.
  function lukisPet(q, dt) {
    const want = q.r && q.r.o.visible && !q.dead ? (q.pt || []) : [];
    q.pf = q.pf || [];
    q.pf.length = Math.min(q.pf.length, want.length);
    want.forEach(([k, st, u, n, s], i) => {
      let f = q.pf[i];
      if (!f || f.k !== k) f = q.pf[i] = { k, x: q.x - .7, y: q.y + .5, t: Math.random() * 5, mv: 0 };
      Object.assign(f, { st, u, n: bersihNama(n) || PET[k].n, s: s | 0 });
      ikut(f, q, [-.8, .8, 0][i % 3], i > 1 ? 1.4 : .7, dt);
      const r = rig('j' + k + st + u, f, () => animal(k, st, u));
      place(r, f.x, f.y, 0, 0, dt); r.o.scale.setScalar(skalaPet(r)); aAnimal(r, f.t, f.mv, 0);
    });
    if (q.kp && KUTIP[q.kp] && q.r && q.r.o.visible && !q.dead) {
      const f = q.kpf && q.kpf.k === q.kp ? q.kpf : (q.kpf = { k: q.kp, x: q.x + .6, y: q.y + .6, t: 0, mv: 0 });
      ikut(f, q, .8, -.7, dt);
      const r = rig('j' + q.kp, f, () => animal(q.kp)); place(r, f.x, f.y, 0, 0, dt); r.o.scale.setScalar(skalaPet(r)); aAnimal(r, f.t, f.mv);
    }
  }
  function ikut(f, q, ox, oy, dt) {
    f.t += dt; f.mv = 0;
    const g = { x: q.x + ox, y: q.y + oy }, l = dist(f, g);
    if (l > 7) { f.x = g.x; f.y = g.y; return; }
    if (l > .5) { const v = Math.min(l, Math.max(4, (q.spd || 3.5) * 1.15) * dt); f.x += (g.x - f.x) / l * v; f.y += (g.y - f.y) / l * v; f.mv = 1; }
  }

  function lukis(q, dt) {
    if (!q.o) return;
    const near = Math.abs(q.x - P.x) + Math.abs(q.y - P.y) < 27;
    const key = JSON.stringify(q.o);
    if (!q.r || q.key !== key) {
      if (q.r) SC.remove(q.r.o);
      q.r = human(q.o); q.key = key; q.r.px = q.x; q.r.py = q.y; q.r.yaw = 0.785; SC.add(q.r.o);
    }
    const r = q.r; r.o.visible = near;
    if (q.m) q.m.o.visible = near && !!q.ride;
    if (!near) return;
    const face = q.an > 0 && q.aim ? q.aim : 0, J = q.jmp, up = J ? Math.sin(Math.PI * Math.min(1, J.t / J.l)) * J.h / 52 : 0;
    if (q.ride && MT[q.ride]) {
      if (!q.m || q.mk !== q.ride) { if (q.m) SC.remove(q.m.o); q.m = animal(q.ride, 1); q.mk = q.ride; q.m.px = q.x; q.m.py = q.y; q.m.yaw = 0.785; SC.add(q.m.o); }
      RIDE_LEG = [.46, -.78, .3, .1];
      const mt = MT[q.ride], m = q.m; m.o.visible = true; m.o.scale.setScalar(1.12 * BW);
      place(m, q.x, q.y, 0, 0, dt, 10); aAnimal(m, q.t, q.mv);
      place(r, q.x, q.y, (mt[4] / 100 + (m.fly ? (m.body.position.y - m.y0) : 0)) * BW, 0, dt, 10); r.yaw = m.yaw; r.o.rotation.y = m.yaw;
    } else {
      if (q.m) q.m.o.visible = false;
      place(r, q.x, q.y, up, face, dt, 18);
    }
    aHuman(r, q.t, { mov: q.mv && !J, atk: q.an, w: q.o.w, air: !!J && !q.ride, aq: J ? Math.min(1, J.t / J.l) : 0, ride: !!q.ride, dead: q.dead ? Math.max(.001, q.deadT || 0) : 0, hurt: q.hitT > 0, cast: q.castT > 0, sk: q.castT > 0 ? q.ske : 0 });
    q.hitT = (q.hitT || 0) - dt;
    r.o.rotation.order = 'YXZ';
    const k = q.dead && !(r.hero && r.hero.FA) ? Math.min(1, (q.deadT || 0) / .6) : 0;
    r.o.rotation.x = -1.5 * k * k; r.o.position.y += k * .16;
    r.o.scale.setScalar(saizWatak(q.o, q.mg));
    sayap(r, q.dead ? '' : q.mg);
  }

  // Pukulan biasa pemain lain: hayunan pedang atau peluru kecil (tiada kerosakan, hanya rupa).
  function pukulJauh(q, p) {
    q.an = 1; q.aim = { x: p.x, y: p.y };
    if (dist(q, P) > 27) return;
    if (p.c === 'pendekar') fx.push({ ef: 'sabet', x: p.x, y: p.y, r: .8, c: p.k || '#ffe0a0', t: 0, l: .28, fl: iso(p.x - q.x, p.y - q.y)[0] >= 0 ? 1 : -1, yw: Math.atan2(p.x - q.x, p.y - q.y) });
    else if (p.c) shots.push({ x: q.x, y: q.y, m: { x: p.x, y: p.y }, c: p.c === 'pawang' ? '#66e0cf' : '#e9d79a', f: () => {} });
  }

  // Ulang rupa skill pemain lain (atau peranti lain bagi watak sendiri): bulatan rune, aura, kesan di sasaran.
  function skillJauh(A, p, V) {
    const s = CLS[p.c]?.sk[p.s]; if (!s) return;
    const o = s[5], tx = p.tx ?? A.x, ty = p.ty ?? A.y, col = { pendekar: '#ffb06a', pawang: '#7af0dc', rimbawan: '#c5f57c' }[p.c];
    A.an = 1; A.aim = { x: tx, y: ty }; A.castT = .35; A.ske = o.e;
    if (dist(A, P) > 27) { if (s[4] === 'buff') { A.buff = { ...o, c: col }; A.buffT = o.t * (p.m || 1); } return; }
    if (A === P) skv(o.e); else if (SKFX[o.e]) V.push({ e: o.e, t: 0, d: SKFX[o.e].d, L: skBuild(o.e) });
    const ef = (x, y, r, l = .7, fol) => fx.push({ ef: o.e, x, y, r, c: col, t: 0, l, fol: fol ? A : 0 });
    const ring = (x, y, r, c) => fx.push({ ring: 1, x, y, r, c, t: 0, l: .5 });
    if (s[4] === 'aoe') { ef(A.x, A.y, o.r, .95); ring(A.x, A.y, o.r, col); }
    if (s[4] === 'heal') { ef(A.x, A.y, 2.4, 1.2, 1); burst(A.x, A.y, '#8ff0c8', 24); }
    if (s[4] === 'buff') { ef(A.x, A.y, 2.2, 1.3, 1); A.buff = { ...o, c: col }; A.buffT = o.t * (p.m || 1); burst(A.x, A.y, col, 24); }
    if (s[4] === 'rain' && o.self) ef(A.x, A.y, o.r, 1.35, 1);
    if (s[4] === 'proj') {
      shots.push({ x: A.x, y: A.y, m: { x: tx, y: ty }, c: o.col, big: 1, f: () => { ef(tx, ty, o.r + .5, .7); ring(tx, ty, o.r, o.col); } });
      if (o.e === 'panah') shots.push({ x: A.x + .5, y: A.y - .5, m: { x: tx, y: ty }, c: o.col, big: 1, f: () => {} });
    }
    if (s[4] === 'rain') for (let k = 0; k < o.n; k++) {
      const R = o.self ? .1 : o.r * .5;
      fx.push({ l: .15 + k * .2, t: 0, done: () => { const c = o.self ? A : { x: tx, y: ty }, x = c.x + rand(-R, R), y = c.y + rand(-R, R); if (!o.self) ef(x, y, o.r * .8, .8); fx.push({ l: o.self ? .01 : .32, t: 0, done: () => ring(x, y, o.r * .8, col) }); } });
    }
  }

  const _label = label;
  label = function () {
    _label();
    if (!ONL.w) return;
    for (const q of ONL.rem.values()) {
      if (!q.r || !q.r.o.visible) continue;
      for (const f of q.pf || []) tagPet(f.x, f.y, f.k, f.st, f.u, f.n, f.s);
      const a = pr(q.x, floorY(q.x, q.y) + (q.ride ? 2.6 : TG + .2) * BW * (q.mg ? 1.1 : 1), q.y);
      if (!a[2]) continue;
      const lawan = pvpOk(q);
      tag(a[0], a[1], q.n + ' Lv' + q.lv + (q.pv ? ' ⚔' : ''), q.dead ? '#b9a8c0' : lawan ? '#ff8a7a' : '#9fe0ff', 14);
      if (q.h < 100 && !q.dead) { G.fillStyle = '#170c1a'; G.fillRect(a[0] - 26, a[1] + 4, 52, 7); G.fillStyle = '#ee5a55'; G.fillRect(a[0] - 25, a[1] + 5, 50 * Math.max(0, q.h / 100), 5); }
    }
  };

  // ---------- PvP ----------
  function pilih(c) {
    let best = null;
    for (const q of ONL.rem.values()) if (q.r && q.r.o.visible && !q.dead && hitAt(c, q, 105, 28)) if (!best || q.x + q.y > best.x + best.y) best = q;
    return best;
  }
  addEventListener('pointerdown', e => {
    if (!ONL.w || !playing || !P || P.dead || e.target !== cv) return;
    const c = at(e), q = pilih(c); if (!q) return;
    if (!pvpOk(q)) {
      if (e.button === 0) toast(q.n + ' · ' + (CLS[q.c] ? CLS[q.c].n : '') + ' Lv' + q.lv + (Z[z].aman ? ' (Kota Pusaka kawasan selamat)' : !ONL.pvp ? ' (tukar ke mod PK untuk bertarung)' : !q.pv ? ' (pemain ini dalam mod Aman)' : ''));
      return;
    }
    e.stopImmediatePropagation(); e.preventDefault();
    shut(); goal = null; P.talk = null; setAuto(0);
    if (e.button === 2) { P.target = q; if (dist(q, P) > 8) { toast('Sasaran terlalu jauh'); return; } if (!P.jmp) { P.path = []; skill(sel, q); } return; }
    if (e.button) return;
    P.target = q; P.path = [];
  }, true);

  const _hurt = hurt;
  hurt = function (m, d, c) {
    if (!m || !m.rp) return _hurt(m, d, c);
    if (!pvpOk(m)) return;
    const cr = Math.random() < .12;
    d = Math.max(1, Math.round(d * rand(.88, 1.12) * (cr ? 1.8 : 1) * PVPK));
    send('h', { to: m.rp, d, i: ONL.w.id, n: ONL.w.nama });
    m.hitT = .15; num(m, d, cr ? '#ffd54f' : '#ffc0b0', cr); beep(cr ? 260 : 190, .07, 'square', .025, 80);
  };

  const _skill = skill;
  skill = function (i, aim) {
    if (ONL.w && !ONL.aktif) return 0;
    const t0 = aim || P.target, ok = _skill(i, aim);
    if (!ok || !ONL.w) return ok;
    { const a = P.aim || t0 || P; S.sk = true; send('sk', { i: ONL.w.id, s: i, c: P.cls, tx: +a.x.toFixed(2), ty: +a.y.toFixed(2), m: +skm(i).toFixed(2) }); }
    const s = CLS[P.cls].sk[i], o = s[5], st = stats(), M = skm(i);
    const q = t0 && t0.rp ? t0 : null;
    const hit = (who, mul, delay) => fx.push({ l: delay, t: 0, done: () => { if (pvpOk(who)) hurt(who, st.atk * mul * M); } });
    if (s[4] === 'aoe') for (const w of ONL.rem.values()) { if (pvpOk(w) && dist(w, P) <= o.r + .4) hit(w, o.m, .15); }
    if (s[4] === 'proj' && q) hit(q, o.m, Math.min(1, dist(q, P) / 12));
    if (s[4] === 'rain') {
      const c = o.self ? P : q;
      if (c) for (const w of ONL.rem.values()) if (pvpOk(w) && dist(w, c) <= o.r) for (let k = 0; k < o.n; k++) hit(w, o.m * .6, .45 + k * .2);
    }
    return ok;
  };

  // ---------- Panel sembang dan PvP ----------
  let onl = null, logEl = null, bilEl = null, pvpB = null, inp = null;
  function panelOnline() {
    if (onl) return;
    onl = mk('div'); onl.id = 'onl'; document.body.append(onl);
    logEl = mk('div', '', onl); logEl.id = 'log';
    const sem = mk('form', '', onl); sem.id = 'sembang';
    inp = mk('input', '', sem); inp.maxLength = 120; inp.placeholder = 'Tulis mesej, tekan Enter';
    mk('button', '', sem, 'Hantar').type = 'submit';
    const siarB = mk('button', 'siar', sem, 'Siar ' + SIAR_HARGA); siarB.type = 'button'; siarB.title = 'Siarkan kepada semua pemain dalam dunia (' + SIAR_HARGA + ' emas)';
    siarB.onclick = () => { const t = inp.value.trim().slice(0, 100); if (!t) { toast('Tulis mesej dahulu'); inp.focus(); return; } if (siar(t)) { inp.value = ''; bukaSembang(false); } };
    const atas = mk('div', 'atas', onl);
    $('bChat').onclick = () => bukaSembang(!onl.classList.contains('buka'));
    pvpB = $('mod'); pvpB.title = 'Mod serangan: AMAN (tak bertarung dengan pemain) atau PK (boleh bertarung dengan pemain lain yang juga mod PK, di luar Kota Pusaka)';
    pvpB.onclick = () => { ONL.pvp = !ONL.pvp; pvpB.classList.toggle('pk', ONL.pvp); pvpB.textContent = ONL.pvp ? 'PK' : 'AMAN'; toast(ONL.pvp ? 'Mod PK. Kota Pusaka tetap kawasan selamat.' : 'Mod Aman.'); if (!ONL.pvp && P.target && P.target.rp) P.target = null; S.metaT = 0; };
    window.tukarWatak = async () => { save(); await simpanAwan(true); location.reload(); };
    bilEl = mk('span', 'bil', atas);
    sem.onsubmit = e => {
      e.preventDefault(); const t = inp.value.trim().slice(0, 120); if (!t) { bukaSembang(false); return; }
      inp.value = ''; send('c', { n: ONL.w.nama, t }); logMsg(ONL.w.nama, t); bukaSembang(false);
    };
    for (const ev of ['keydown', 'keyup']) inp.addEventListener(ev, e => { e.stopPropagation(); if (ev === 'keydown' && e.key === 'Escape') bukaSembang(false); });
    addEventListener('keydown', e => {
      if (e.key !== 'Enter' || !playing || document.activeElement === inp || /INPUT|TEXTAREA/.test(document.activeElement?.tagName || '')) return;
      e.preventDefault(); bukaSembang(true);
    }, true);
    bilangan();
  }
  // ---------- Siaran dunia (semua pemain) ----------
  const SIAR_HARGA = 50; let siarAkhir = 0, banner = null; const siarQ = [];
  function sertaiDunia() {
    if (ONL.dunia) return;
    const ch = ONL.dunia = sb.channel('rimba:dunia', { config: { broadcast: { self: false } } });
    ch.on('broadcast', { event: 'siar' }, ({ payload: p }) => tunjukSiar(String(p.n).slice(0, 14), String(p.t).slice(0, 100)));
    ch.subscribe();
  }
  function siar(t) {
    if (!ONL.dunia) return false;
    if (now() - siarAkhir < 15) { toast('Tunggu sebentar sebelum siar lagi'); return false; }
    if (P.gold < SIAR_HARGA) { toast('Siaran perlukan ' + SIAR_HARGA + ' emas'); return false; }
    P.gold -= SIAR_HARGA; siarAkhir = now(); save();
    ONL.dunia.send({ type: 'broadcast', event: 'siar', payload: { n: ONL.w.nama, t } });
    tunjukSiar(ONL.w.nama, t); return true;
  }
  function tunjukSiar(n, t) {
    logMsg(null, '[Siaran] ' + n + ': ' + t, 'siar');
    siarQ.push(n + ': ' + t); if (!banner) mainBanner();
  }
  function mainBanner() {
    const t = siarQ.shift(); if (!t) { banner = null; return; }
    banner = mk('div', '', document.body); banner.id = 'siaran';
    const sp = mk('span', '', banner, '📢 ' + t);
    const w = banner.clientWidth, d = sp.offsetWidth, dur = Math.max(8, (w + d) / 90);
    sp.animate([{ transform: 'translateX(' + w + 'px)' }, { transform: 'translateX(' + (-d) + 'px)' }], { duration: dur * 1000, easing: 'linear' }).onfinish = () => { banner.remove(); mainBanner(); };
  }

  function bukaSembang(on) { onl.classList.toggle('buka', on); if (on) { for (const k in keys) delete keys[k]; inp.focus(); logEl.scrollTop = logEl.scrollHeight; } else inp.blur(); }
  function bilangan() { if (bilEl) bilEl.textContent = (ONL.rem.size + 1) + ' pemain di sini'; }
  function logMsg(n, t, cls) {
    if (!logEl) return;
    const p = mk('p', cls || '', logEl);
    if (n) { mk('b', '', p, n + ': '); p.append(t); } else p.textContent = t;
    while (logEl.children.length > 30) logEl.firstChild.remove();
    logEl.scrollTop = logEl.scrollHeight;
  }

  // ---------- Mula ----------
  addEventListener('beforeunload', () => { if (ONL.w) save(); });
  const pulih = /type=recovery/.test(location.hash + location.search);
  MUATAN.teks('Menyambung ke Server');
  VERSI.sedia.then(() => VERSI.baru && !pulih ? skrinVersi() : sb.auth.getSession().then(r => pulih ? (tab = 'baru', skrinMasuk('Masukkan kata laluan baru anda.', 1)) : r.data.session ? skrinWatak() : skrinMasuk())).catch(() => skrinMasuk('Tiada sambungan ke server. Semak internet anda dan cuba lagi.'));
})();

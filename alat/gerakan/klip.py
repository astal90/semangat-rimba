# Klip Mixamo yang dibakar: nama -> (fail, ulang, simpan_xz, bingkai_sesaat, mula, tamat). tamat 0 = sampai habis.
# ulang + simpan_xz membuang hanyutan ke depan tetapi mengekalkan langkah badan.
_ = 'sword_and_shield_'
KLIP = {
    'siap': (_+'idle__4_', True, True, 15, 0, 0),
    'tebas1': (_+'slash', True, True, 30, 0, 0), 'tebas2': (_+'slash__3_', True, True, 30, 0, 0), 'tebas3': (_+'slash__5_', True, True, 30, 0, 0),
    'pusing1': (_+'attack__2_', True, True, 30, 0, 0), 'pusing2': (_+'attack__3_', True, True, 30, 0, 0), 'terkam': (_+'attack', True, True, 24, 0, 0),
    'rangkai': (_+'slash__2_', True, True, 24, 0, 0), 'seru': (_+'power_up', True, True, 15, 0, 0),
    'mantera1': (_+'casting__2_', True, True, 24, 0, 0), 'mantera2': (_+'casting', True, True, 24, 0, 0),
    'kena1': (_+'impact__3_', True, True, 24, 0, 0), 'kena2': (_+'impact__2_', True, True, 24, 0, 0), 'lompat': (_+'jump__2_', True, True, 24, 0, 0),
}
KEKAL = ['idle', 'lari', 'mati']  # klip dari anim-f.js lama yang terus dipakai (fail asalnya tiada dalam pek)

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# 1. Deklarasi Variabel (Semesta Pembicaraan)
# Input
barang = ctrl.Antecedent(np.arange(0, 101, 1), 'barang_terjual') # [0-100]
permintaan = ctrl.Antecedent(np.arange(0, 301, 1), 'permintaan') # [0-300]
harga = ctrl.Antecedent(np.arange(0, 100001, 1), 'harga_per_item') # [0-100000]
profit = ctrl.Antecedent(np.arange(0, 4000001, 1), 'profit') # [0-4000000]
# Output
stok = ctrl.Consequent(np.arange(0, 1001, 1), 'stok_makanan') # [0-1000]

# 2. Fuzzifikasi (Menentukan Himpunan & Titik Koordinat)
barang['rendah'] = fuzz.trimf(barang.universe, [0, 0, 40])
barang['sedang'] = fuzz.trimf(barang.universe, [30, 50, 70])
barang['tinggi'] = fuzz.trapmf(barang.universe, [60, 100, 100, 100])

permintaan['rendah'] = fuzz.trimf(permintaan.universe, [0, 0, 100])
permintaan['sedang'] = fuzz.trimf(permintaan.universe, [50, 150, 250])
permintaan['tinggi'] = fuzz.trapmf(permintaan.universe, [200, 300, 300, 300])

harga['murah'] = fuzz.trimf(harga.universe, [0, 0, 40000])
harga['sedang'] = fuzz.trimf(harga.universe, [30000, 50000, 80000])
harga['mahal'] = fuzz.trapmf(harga.universe, [60000, 100000, 100000, 100000])

profit['rendah'] = fuzz.trimf(profit.universe, [0, 0, 1000000])
profit['sedang'] = fuzz.trimf(profit.universe, [1000000, 2000000, 2500000])
profit['tinggi'] = fuzz.trapmf(profit.universe, [1500000, 2500000, 4000000, 4000000])

stok['sedang'] = fuzz.trimf(stok.universe, [100, 500, 900])
stok['banyak'] = fuzz.trapmf(stok.universe, [600, 1000, 1000, 1000])

# 3. Evaluasi Rules (Berdasarkan PDF)
rule1 = ctrl.Rule(barang['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule2 = ctrl.Rule(barang['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule3 = ctrl.Rule(barang['tinggi'] & permintaan['sedang'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule4 = ctrl.Rule(barang['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule5 = ctrl.Rule(barang['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule6 = ctrl.Rule(barang['rendah'] & permintaan['rendah'] & harga['sedang'] & profit['sedang'], stok['sedang'])

# 4. Control System & Simulasi
stok_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
simulasi_stok = ctrl.ControlSystemSimulation(stok_ctrl)

# Input nilai dari soal
simulasi_stok.input['barang_terjual'] = 80
simulasi_stok.input['permintaan'] = 255
simulasi_stok.input['harga_per_item'] = 25000
simulasi_stok.input['profit'] = 3500000

# Kalkulasi Defuzzifikasi
simulasi_stok.compute()
print(f"Stok Makanan yang harus disediakan: {simulasi_stok.output['stok_makanan']:.2f} unit")
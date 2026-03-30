# Import library yang dibutuhkan
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# 1. Menyiapkan variabel input (Antecedent) dan output (Consequent)
# Suhu: rentang 0 - 40
suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
# Kelembapan: rentang 0 - 100
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
# Kecepatan Kipas: rentang 0 - 100
kecepatan = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')

# 2. Menyiapkan Himpunan Fuzzy (Fungsi Keanggotaan)
# Variabel Suhu: Dingin, Normal, Panas
suhu['dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['normal'] = fuzz.trimf(suhu.universe, [10, 20, 30])
suhu['panas'] = fuzz.trimf(suhu.universe, [20, 40, 40])

# Variabel Kelembapan: Kering, Sedang, Lembap
kelembapan['kering'] = fuzz.trimf(kelembapan.universe, [0, 0, 50])
kelembapan['sedang'] = fuzz.trimf(kelembapan.universe, [25, 50, 75])
kelembapan['lembap'] = fuzz.trimf(kelembapan.universe, [50, 100, 100])

# Variabel Kecepatan Kipas: Pelan, Sedang, Cepat
kecepatan['pelan'] = fuzz.trimf(kecepatan.universe, [0, 0, 50])
kecepatan['sedang'] = fuzz.trimf(kecepatan.universe, [25, 50, 75])
kecepatan['cepat'] = fuzz.trimf(kecepatan.universe, [50, 100, 100])

# 3. Menyiapkan Aturan Fuzzy (Fuzzy Rules)
# Aturan 1: Jika suhu DINGIN atau kelembapan KERING, maka kecepatan PELAN
aturan1 = ctrl.Rule(suhu['dingin'] | kelembapan['kering'], kecepatan['pelan'])

# Aturan 2: Jika suhu NORMAL dan kelembapan SEDANG, maka kecepatan SEDANG
aturan2 = ctrl.Rule(suhu['normal'] & kelembapan['sedang'], kecepatan['sedang'])

# Aturan 3: Jika suhu PANAS atau kelembapan LEMBAP, maka kecepatan CEPAT
aturan3 = ctrl.Rule(suhu['panas'] | kelembapan['lembap'], kecepatan['cepat'])

# 4. Membuat Inference Engine dan Sistem Fuzzy
engine = ctrl.ControlSystem([aturan1, aturan2, aturan3])
system = ctrl.ControlSystemSimulation(engine)

# 5. Menguji Sistem dengan Input Tertentu
# Contoh: Suhu ruangan 32°C dan Kelembapan 80%
print("--- Simulasi Pengatur Kecepatan Kipas ---")
system.input['suhu'] = 32
system.input['kelembapan'] = 80

# Melakukan perhitungan output
system.compute()

# Menampilkan hasil
print(f"Input Suhu       : 32 °C")
print(f"Input Kelembapan : 80 %")
print(f"Output Kecepatan : {system.output['kecepatan']:.2f}")

# (Opsional) Menampilkan grafik dari fungsi keanggotaan dan output
# kecepatan.view(sim=system)
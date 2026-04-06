import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# 1. Deklarasi Variabel
info = ctrl.Antecedent(np.arange(0, 101, 1), 'informasi')
syarat = ctrl.Antecedent(np.arange(0, 101, 1), 'persyaratan')
petugas = ctrl.Antecedent(np.arange(0, 101, 1), 'petugas')
sarpras = ctrl.Antecedent(np.arange(0, 101, 1), 'sarpras')
kepuasan = ctrl.Consequent(np.arange(0, 401, 1), 'kepuasan')

# 2. Fuzzifikasi (Fungsi Keanggotaan Input)
for var in [info, syarat, petugas, sarpras]:
    # Bentuk Trapesium (Datar dari 0 ke 40, turun ke 0 di 65)
    var['tidak_memuaskan'] = fuzz.trapmf(var.universe, [0, 0, 40, 65])
    
    # Bentuk Segitiga (Naik dari 40, puncak di 65, turun ke 90)
    var['cukup_memuaskan'] = fuzz.trimf(var.universe, [40, 65, 90])
    
    # Bentuk Trapesium (Naik dari 65, datar dari 90 ke 100)
    var['memuaskan'] = fuzz.trapmf(var.universe, [65, 90, 100, 100])

kepuasan['tidak_memuaskan']    = fuzz.trapmf(kepuasan.universe, [0, 0, 50, 75])
kepuasan['kurang_memuaskan']   = fuzz.trapmf(kepuasan.universe, [50, 75, 100, 150])
kepuasan['cukup_memuaskan']   = fuzz.trapmf(kepuasan.universe, [100, 150, 250, 275])
kepuasan['memuaskan']         = fuzz.trapmf(kepuasan.universe, [250, 275, 325, 350])
kepuasan['sangat_memuaskan']  = fuzz.trapmf(kepuasan.universe, [325, 350, 400, 400])

# 3. Evaluasi Rules (13 Aturan dari PDF)
# Rule 1-6
r1 = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['tidak_memuaskan'])
r2 = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['tidak_memuaskan'])
r3 = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['memuaskan'], kepuasan['tidak_memuaskan'])
r4 = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['tidak_memuaskan'])
r5 = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['tidak_memuaskan'])
r6 = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['memuaskan'], kepuasan['cukup_memuaskan'])

# Rule 7-13
r7 = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['tidak_memuaskan'])
r8 = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
r9 = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['cukup_memuaskan'])
r10 = ctrl.Rule(info['cukup_memuaskan'] & syarat['cukup_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['memuaskan'], kepuasan['memuaskan'])
r11 = ctrl.Rule(info['cukup_memuaskan'] & syarat['cukup_memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['memuaskan'])
r12 = ctrl.Rule(info['cukup_memuaskan'] & syarat['memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['sangat_memuaskan'])
r13 = ctrl.Rule(info['memuaskan'] & syarat['memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['sangat_memuaskan'])

# 4. Simulasi
kepuasan_ctrl = ctrl.ControlSystem([r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, r12, r13])
simulasi_kepuasan = ctrl.ControlSystemSimulation(kepuasan_ctrl)

# Input nilai
simulasi_kepuasan.input['informasi'] = 80
simulasi_kepuasan.input['persyaratan'] = 60
simulasi_kepuasan.input['petugas'] = 50
simulasi_kepuasan.input['sarpras'] = 90

simulasi_kepuasan.compute()
print(f"Tingkat Kepuasan Pelayanan: {simulasi_kepuasan.output['kepuasan']:.2f}")
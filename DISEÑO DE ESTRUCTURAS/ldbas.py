import math

def pausar():
    input("\n[EXE] para continuar...")

def pedir_unidades():
    print("\n1: SI (MPa, mm) | 2: US (psi, in)")
    return 2 if input("Unidades (1/2) [1]: ") == "2" else 1

def ld_traccion():
    print("\n=== 1. LONGITUD DESARROLLO TRACCION (ld) ===")
    u = pedir_unidades()
    db = float(input("Diametro barra db (mm o in): "))
    fy = float(input("fy (MPa o psi): "))
    fc = float(input("f'c (MPa o psi): "))
    lam = float(input("Factor liviano lambda [1.0]: ") or "1.0")
    pos = input("Barra superior (>300mm/12in conc abajo)? (s/n) [n]: ")
    epox = input("Epoxico: 0=No, 1=Si(<recub), 2=Si(otros) [0]: ") or "0"
    cc = float(input("Recubrimiento libre cc (mm o in): "))
    s_l = float(input("Separacion libre entre barras s_libre (mm o in): "))
    atr = float(input("Area estribo Atr que cruza falla (mm2/in2) [0]: ") or "0")
    s_tr = float(input("Espaciamiento estribos s (mm o in) [0]: ") or "0")
    n_b = float(input("Num barras desarrolladas/empalmadas n [1]: ") or "1")
    as_r = float(input("Factor (As_req / As_prov) [1.0]: ") or "1.0")

    ul = "mm" if u == 1 else "in"
    rt = min(math.sqrt(fc), 8.3 if u == 1 else 100.0)
    psi_t = 1.3 if pos.lower() == "s" else 1.0
    psi_e = 1.5 if epox == "1" else (1.2 if epox == "2" else 1.0)
    psi_te = min(1.7, psi_t * psi_e)
    lim_db = 19.5 if u == 1 else 0.76
    psi_s = 0.8 if db <= lim_db else 1.0

    cb1, cb2 = cc + 0.5 * db, 0.5 * s_l + 0.5 * db
    cb = min(cb1, cb2)
    ktr = (40.0 * atr) / (s_tr * n_b) if (atr > 0 and s_tr > 0) else 0.0
    conf_raw = (cb + ktr) / db
    conf = min(2.5, conf_raw)

    print("\n[Paso 1] Factores de modificacion:")
    print("  psi_t={:.2f}, psi_e={:.2f}, psi_t*e={:.2f} (<=1.7), psi_s={:.2f}".format(
        psi_t, psi_e, psi_te, psi_s))
    print("  lambda={:.2f}, sqrt(f'c)={:.2f}".format(lam, rt))
    print("\n[Paso 2] Termino de confinamiento (cb + Ktr)/db:")
    print("  cb = min({:.2f}, {:.2f}) = {:.2f} {}".format(cb1, cb2, cb, ul))
    print("  Ktr = 40*Atr/(s*n) = 40*{:.1f}/({:.1f}*{:.0f}) = {:.2f} {}".format(
        atr, s_tr, n_b, ktr, ul))
    print("  (cb+Ktr)/db = {:.3f} -> Usar {:.3f} (limite <=2.5)".format(conf_raw, conf))
    pausar()

    c1 = (2.1 if u == 1 else 25.0) if db <= lim_db else (1.7 if u == 1 else 20.0)
    c2 = (1.4 if u == 1 else 16.67) if db <= lim_db else (1.1 if u == 1 else 13.33)
    c_s = c1 if (cc >= db and s_l >= db) else c2
    ld_simp = (fy * psi_te / (c_s * lam * rt)) * db
    c_gen = 1.1 if u == 1 else 40.0 / 3.0
    ld_gen = (fy / (c_gen * lam * rt)) * (psi_te * psi_s / conf) * db
    ld_min = 300.0 if u == 1 else 12.0

    print("\n[Paso 3] Ecuacion Simplificada vs Ecuacion General:")
    print("  a) Simplificada (coef={:.2f}): ld_base = {:.1f} {}".format(c_s, ld_simp, ul))
    print("     Con As_r/As_p ({:.3f}): ld = {:.1f} {}".format(as_r, max(ld_min, ld_simp * as_r), ul))
    print("  b) General (C.12-1): ld_base = {:.1f} {}".format(ld_gen, ul))
    print("     Con As_r/As_p ({:.3f}): ld = {:.1f} {}".format(as_r, max(ld_min, ld_gen * as_r), ul))
    pausar()

def ldh_gancho_cabeza():
    print("\n=== 2. GANCHO ESTANDAR (ldh) Y CABEZA (ldt) ===")
    u = pedir_unidades()
    db = float(input("Diametro barra db (mm o in): "))
    fy = float(input("fy (MPa o psi): "))
    fc = float(input("f'c (MPa o psi): "))
    lam = float(input("Factor lambda [1.0]: ") or "1.0")
    epox = input("Con recubrimiento epoxico? (s/n) [n]: ")
    f_rec = input("Cumple recub lateral y trasero p/ 0.7? (s/n) [n]: ")
    f_est = input("Cumple estribos confinados (s<=3db) p/ 0.8? (s/n) [n]: ")
    as_r = float(input("Factor (As_req / As_prov) [1.0]: ") or "1.0")

    ul = "mm" if u == 1 else "in"
    rt = min(math.sqrt(fc), 8.3 if u == 1 else 100.0)
    psi_e = 1.2 if epox.lower() == "s" else 1.0
    psi_c = 0.7 if f_rec.lower() == "s" else 1.0
    psi_r = 0.8 if f_est.lower() == "s" else 1.0

    c_h = 0.24 if u == 1 else 0.02
    ldh_b = (c_h * psi_e * fy / (lam * rt)) * db
    ldh_m = ldh_b * psi_c * psi_r * as_r
    ldh_min = max(8.0 * db, 150.0 if u == 1 else 6.0)
    ldh = max(ldh_m, ldh_min)

    d_dob = 6.0 * db if db <= (25.5 if u == 1 else 1.01) else (
            8.0 * db if db <= (36.0 if u == 1 else 1.42) else 10.0 * db)
    ext_90, ext_180 = 12.0 * db, max(4.0 * db, 65.0 if u == 1 else 2.5)
    alt_90 = d_dob / 2.0 + db + ext_90
    c_t = 0.19 if u == 1 else 0.016
    ldt = max((c_t * psi_e * fy / math.sqrt(fc)) * db * as_r, 8.0 * db, 150.0 if u == 1 else 6.0)

    print("\n[Paso 1] Gancho Estandar en Traccion (ldh):")
    print("  ldh_basica = ({}*psi_e*fy/(lam*sqrt(f'c)))*db = {:.1f} {}".format(c_h, ldh_b, ul))
    print("  ldh = {:.1f}*{:.2f}*{:.2f}*{:.3f} = {:.1f} (Min={:.1f}) -> {:.1f} {}".format(
        ldh_b, psi_c, psi_r, as_r, ldh_m, ldh_min, ldh, ul))
    print("  D_doblez={:.1f}, Cola_90={:.1f}, Cola_180={:.1f}, Alt_90={:.1f} {}".format(
        d_dob, ext_90, ext_180, alt_90, ul))
    print("\n[Paso 2] Barra con Cabeza (ldt): ldt = {:.1f} {}".format(ldt, ul))
    pausar()

def ldc_compresion():
    print("\n=== 3. LONGITUD DESARROLLO COMPRESION (ldc) ===")
    u = pedir_unidades()
    db = float(input("Diametro barra db (mm o in): "))
    fy = float(input("fy (MPa o psi): "))
    fc = float(input("f'c (MPa o psi): "))
    lam = float(input("Factor lambda [1.0]: ") or "1.0")
    conf = input("Confinada con espiral o estribos #4@100mm/4in? (s/n) [n]: ")
    as_r = float(input("Factor (As_req / As_prov) [1.0]: ") or "1.0")

    ul = "mm" if u == 1 else "in"
    rt = min(math.sqrt(fc), 8.3 if u == 1 else 100.0)
    if u == 1:
        ldc1, ldc2, l_min = (0.24 * fy / (lam * rt)) * db, 0.043 * fy * db, 200.0
    else:
        ldc1, ldc2, l_min = (0.02 * fy / (lam * rt)) * db, 0.0003 * fy * db, 8.0
    ldc_b = max(ldc1, ldc2)
    f_c = 0.75 if conf.lower() == "s" else 1.0
    print("\n[Paso 1] Term 1 = {:.1f}, Term 2 = {:.1f} -> ldc_bas = {:.1f} {}".format(
        ldc1, ldc2, ldc_b, ul))
    print("[Paso 2] Con factores ({:.2f} y {:.3f}): ldc = {:.1f} {}".format(
        f_c, as_r, max(l_min, ldc_b * f_c * as_r), ul))
    pausar()

def empalmes_traslapo():
    print("\n=== 4. EMPALMES POR TRASLAPO (TRACCION / COLUMNA) ===")
    sub = input("1: Traccion (Clase A/B) | 2: Compresion/Columna: ")
    u = pedir_unidades()
    ul = "mm" if u == 1 else "in"

    if sub == "1":
        ld = float(input("Longitud desarrollo traccion ld (mm o in): "))
        as_ratio = float(input("Relacion As_prov / As_req [1.0]: ") or "1.0")
        pct_emp = float(input("% de barras empalmadas [100]: ") or "100")
        l_min = 300.0 if u == 1 else 12.0
        es_a = (as_ratio >= 2.0 and pct_emp <= 50.0)
        lst_a, lst_b = max(l_min, 1.0 * ld), max(l_min, 1.3 * ld)
        print("\n[Paso 1] Condicion: As_p/As_r={:.2f}, %emp={:.0f}% -> CLASE {}".format(
            as_ratio, pct_emp, "A" if es_a else "B"))
        print("[Paso 2] Clase A(1.0ld)={:.1f}, Clase B(1.3ld)={:.1f} {}".format(lst_a, lst_b, ul))
    else:
        db1 = float(input("Diametro barra menor db1 (mm o in): "))
        db2 = float(input("Diametro barra mayor db2 [db1]: ") or str(db1))
        fy = float(input("fy (MPa o psi): "))
        fc = float(input("f'c (MPa o psi): "))
        tc = input("Confinamiento: 0=Normal, 1=Estribos(0.83), 2=Espiral(0.75) [0]: ") or "0"
        f_emp = 0.83 if tc == "1" else (0.75 if tc == "2" else 1.0)
        f_ldc = 0.75 if tc == "2" else 1.0
        rt = min(math.sqrt(fc), 8.3 if u == 1 else 100.0)
        l_min = 300.0 if u == 1 else 12.0
        if u == 1:
            c_sc = (0.071 * fy if fy <= 420.0 else 0.13 * fy - 24.0) * (4.0 / 3.0 if fc < 21.0 else 1.0)
            lsc, ldc2 = max(l_min, c_sc * db1 * f_emp), max(200.0, max(0.24 * fy / rt, 0.043 * fy) * db2 * f_ldc)
        else:
            c_sc = (0.0005 * fy if fy <= 60000.0 else 0.0009 * fy - 24.0) * (4.0 / 3.0 if fc < 3000.0 else 1.0)
            lsc, ldc2 = max(l_min, c_sc * db1 * f_emp), max(8.0, max(0.02 * fy / rt, 0.0003 * fy) * db2 * f_ldc)
        print("\n[Paso 1] Empalme barra menor: lsc = {:.1f} {}".format(lsc, ul))
        print("[Paso 2] Desarrollo barra mayor: ldc = {:.1f} {}".format(ldc2, ul))
        print("[Paso 3] Gobernante = max(lsc, ldc) = {:.1f} {}".format(max(lsc, ldc2), ul))
    pausar()

def guia_paso_a_paso_ld():
    print("\n=== 5. GUIA DESCRIPTIVA PASO A PASO (NSR-10 C.12) ===")
    print("1: Identificar ejercicio (Barra vs Fleje)")
    print("2: Parte 1 - Ejercicio de BARRA (ld, Pasos 1 a 7)")
    print("3: Parte 2 - Ejercicio de FLEJE y Gancho (ldh, Pasos 1 a 5)")
    s = input("Seleccione (1/2/3): ")
    if s == "1":
        print("\n- Si pide ld de barra recta -> BARRA (Parte 1).")
        print("  (El fleje solo aporta Atr y s para Ktr; no se calcula su long).")
        print("- Si pide ldh de barra con gancho -> BARRA CON GANCHO (Parte 2, P.5).")
        print("- Si pide gancho, extension o doblado de estribo -> FLEJE (Parte 2).")
    elif s == "2":
        print("\n[Formula] ld = [fy/(1.1*lam*sqrt(f'c))]*[psi_t*e*s/((cb+Ktr)/db)]*db")
        print("[Paso 1] Datos y db: #3=9.5, #4=12.7, #5=15.9, #6=19.1, #7=22.2, #8=25.4mm")
        print("[Paso 2] Factores: psi_t=1.3(sup >300mm) o 1.0 | psi_e=1.0(sin epox),")
        print("  1.5(epox recub<3db o s<6db) o 1.2 | psi_t*psi_e<=1.7")
        print("  psi_s=0.8(#6 o menor) o 1.0(#7 o mayor) | lam=1.0(normal).")
        pausar()
        print("[Paso 3] Ktr = 40*Atr/(s*n). Atr=ramas*Ab_est, s=sep est, n=barras.")
        print("[Paso 4] cb = menor entre (recub+d_est+db/2) y (sep_centro/2).")
        print("[Paso 5] Calcula (cb+Ktr)/db. Si da > 2.5, SE USA 2.5 (clave quiz!).")
        print("[Paso 6 y 7] Reemplaza en ld y verifica ld >= 300 mm.")
        print("[Simplificada C.12.2.2] (#6 o <): divisor 2.1 | (#7 o >): divisor 1.7.")
    elif s == "3":
        print("\n[Paso 1] Gancho 90 o 135 deg (135 obligatorio en sismico DMO/DES).")
        print("[Paso 2] Extension (C.7.1.3): 90(#5 o <)=6db(>=60mm); 90(#6-#8)=12db;")
        print("  135(#5 o < y sismico conf)=6db(>=75mm).")
        print("[Paso 3] Diam min doblado: Estribos #3-#5 = 4db | Barras #3-#8 = 6db.")
        print("[Paso 4] Colocacion: rodear barra long en doblez; s_max <= d/2 o 600mm.")
        print("[Paso 5] Barra con gancho ldh = (0.24*psi_e*fy/(lam*sqrt(f'c)))*db")
        print("  Minimo 8db y 150mm. Factores: *0.7 (recub lat>=65 y ext>=50mm),")
        print("  *0.8 (estribos con s<=3db en ldh).")
    pausar()

def menu():
    while True:
        print("\n==============================")
        print("  LONG. DESARROLLO BASICO (ld)")
        print("==============================")
        print("1. Traccion barras rectas (ld)")
        print("2. Gancho (ldh) y Cabeza (ldt)")
        print("3. Compresion barras (ldc)")
        print("4. Empalmes por traslapo")
        print("5. Guia Paso a Paso (C.12 Quiz)")
        print("0. Salir")
        op = input("Opcion: ")
        if op == "1":
            ld_traccion()
        elif op == "2":
            ldh_gancho_cabeza()
        elif op == "3":
            ldc_compresion()
        elif op == "4":
            empalmes_traslapo()
        elif op == "5":
            guia_paso_a_paso_ld()
        elif op == "0":
            break

menu()

import math

def pausar():
    input("\n[EXE] para continuar...")

# Tabla Pag. 2 del cuaderno: Q/Qo (0.01 a 0.10 y general) -> (V/Vo, d/D, R/Ro, H/D)
TABLA_P2 = {
    0.01: (0.292, 0.092, 0.239, 0.041),
    0.02: (0.362, 0.124, 0.315, 0.067),
    0.03: (0.400, 0.148, 0.370, 0.086),
    0.04: (0.427, 0.166, 0.410, 0.102),
    0.05: (0.453, 0.182, 0.449, 0.116),
    0.06: (0.473, 0.196, 0.481, 0.128),
    0.07: (0.492, 0.210, 0.510, 0.140),
    0.08: (0.505, 0.220, 0.530, 0.151),
    0.09: (0.520, 0.232, 0.554, 0.161),
    0.10: (0.540, 0.248, 0.586, 0.170),
    0.11: (0.553, 0.258, 0.606, 0.179)
}

def rel_circ(q_r):
    if q_r <= 0:
        return 0.0, 0.0, 0.0
    if q_r >= 1.0:
        return 1.0, 1.0, 1.0
    lo, hi = 0.01, 2.0 * math.pi - 0.01
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        a_r = (mid - math.sin(mid)) / (2.0 * math.pi)
        rh_r = 1.0 - math.sin(mid) / mid
        if a_r * (rh_r ** (2.0 / 3.0)) < q_r:
            lo = mid
        else:
            hi = mid
    th = 0.5 * (lo + hi)
    d_d = 0.5 * (1.0 - math.cos(0.5 * th))
    r_r = 1.0 - math.sin(th) / th
    return r_r ** (2.0 / 3.0), d_d, r_r

def q_hunter(ud):
    # Pag. 3 y 16: 3 < UD <= 240 vs 240 < UD < 1000
    if ud <= 240:
        return 0.1163 * (ud ** 0.6875), "0.1163 * ({:.0f})^0.6875".format(ud)
    return 0.074 * (ud ** 0.7504), "0.074 * ({:.0f})^0.7504".format(ud)

def tramo_apto():
    print("\n=== 1. RAMAL HORIZONTAL APTO TIPO (PAG. 1 A 6) ===")
    print("UD Parcial: WC=3, SP=1, LM=1, DCH=2, LP=2, LVDR=2, LVR=2")
    ud = float(input("Unidades de Descarga del tramo (UD): "))
    wc = input("Tramo tiene WC o viene de 4\"? (s/n) [n]: ") or "n"
    s_def = "0.01" if wc.lower() == "s" else "0.02"
    so = float(input("Pendiente S (m/m, ej. 0.02 o 0.01) [{}]: ".format(s_def)) or s_def)
    if so >= 0.2:
        so /= 100.0

    q_exact, f_str = q_hunter(ud)
    q_red = round(q_exact, 2)
    print("\n[Paso 1] Caudal Hunter Modificado (Pag. 3 y 6):")
    print("  Q = {} = {:.4f} -> Usar Q = {:.2f} L/s".format(f_str, q_exact, q_red))
    q_ls = float(input("Confirmar Q (L/s) [{:.2f}]: ".format(q_red)) or str(q_red))
    q_m3 = q_ls / 1000.0

    n = 0.009
    d_teo_m = 1.55 * ((q_m3 * n / math.sqrt(so)) ** (3.0 / 8.0))
    d_teo_in = (d_teo_m * 1000.0) / 25.4
    print("\n[Paso 2] Diametro por Manning Invertido (Pag. 6):")
    print("  D = 1.55 * ({:.5f} * 0.009 / {:.3f}^0.5)^(3/8)".format(q_m3, so))
    print("  D = {:.4f} m = {:.2f}\" (pulg)".format(d_teo_m, d_teo_in))

    # Seleccionar diametro comercial segun tabla Pag. 5
    if wc.lower() == "s" or d_teo_in > 3.0:
        nom_s, d_int_m = "4\"", 0.10770
    elif d_teo_in <= 1.5:
        nom_s, d_int_m = "1 1/2\"", 0.04268
    elif d_teo_in <= 2.0:
        nom_s, d_int_m = "2\"", 0.05449
    else:
        nom_s, d_int_m = "3\"", 0.07619
    print("  -> Segun Tabla PVC Pag. 5: Adoptar {} (D_int = {:.5f} m)".format(nom_s, d_int_m))
    d_m = float(input("D_int (m) [{:.5f}]: ".format(d_int_m)) or str(d_int_m))

    while True:
        rho = d_m / 4.0
        vo = (1.0 / n) * (rho ** (2.0 / 3.0)) * math.sqrt(so)
        ao = 0.25 * math.pi * d_m * d_m
        qo_ls = vo * ao * 1000.0
        q_qo = q_ls / qo_ls
        q_qo_r = round(q_qo, 2)

        if q_qo_r in TABLA_P2:
            v_vo, d_d, r_ro, h_d = TABLA_P2[q_qo_r]
            origen = "Tabla Pag.2 (para Q/Qo={:.2f})".format(q_qo_r)
        else:
            v_vo, d_d, r_ro = rel_circ(q_qo_r)
            h_d = d_d
            origen = "Calculado (para Q/Qo={:.2f})".format(q_qo_r)

        vr = v_vo * vo
        rhr = r_ro * rho
        tau_o = 1000.0 * rhr * so
        yn_p1 = d_m * 0.858451597 * (q_qo ** 0.589682401)

        print("\n[Paso 3] Tubo Lleno y Relaciones (S = {:.3f} m/m):".format(so))
        print("  Vo = {:.2f} m/s | Qo = {:.2f} L/s | Qd/Qo = {:.3f} -> {:.2f}".format(
            vo, qo_ls, q_qo, q_qo_r))
        print("  De {}: V/Vo={:.3f}, d/D={:.3f}, R/Ro={:.3f}, H/D={:.3f}".format(
            origen, v_vo, d_d, r_ro, h_d))
        print("  (Ec. Pag.1: yn = {:.4f} m -> yn/D = {:.3f})".format(yn_p1, yn_p1 / d_m))
        print("  VR = {:.2f} m/s | yw/D (o H/D) = {:.3f} (<=0.70)".format(vr, h_d))
        print("  RHr = R/Ro * (D/4) = {:.3f} * {:.5f} = {:.5f} m".format(r_ro, rho, rhr))
        print("  Fuerza Tractiva: tau_o = 1000 * {:.5f} * {:.3f} = {:.4f} kgf/m2".format(
            rhr, so, tau_o))
        if tau_o < 0.15:
            print("  ALERTA (Pag.5): tau_o < 0.15 kgf/m2! (Si es WC-2, subir S a 0.02)")
            if (input("Recalcular subiendo pendiente S a 0.02 (2%)? (s/n) [s]: ") or "s").lower() == "s":
                so = 0.02
                continue
        else:
            print("  -> CUMPLE (tau_o >= 0.15 kgf/m2 y yw/D <= 0.70).")
        break
    pausar()

def bajantes_edificio():
    print("\n=== 2. BAJANTES BAR 1 A 5 (PAG. 6 A 11) ===")
    print("OJO Pag.7: El 1er piso NO se conecta a la bajante!")
    ud_piso = float(input("UD que entran a la bajante por piso (ej. 7,6,4,5,2): "))
    n_tot = int(input("Num. total de pisos del edificio (ej. 14) [14]: ") or "14")
    n_con = n_tot - 1
    udt = ud_piso * n_con
    wc = input("Esta bajante recibe inodoro WC? (s/n) [s]: ") or "s"
    print("Relacion r (Pag.7): 1: 7/24 (0.2917) | 2: 1/3 (0.3333) | 3: 1/4 (0.25)")
    op_r = input("Seleccione r (1/2/3) [1]: ") or "1"
    r = 1.0 / 3.0 if op_r == "2" else (0.25 if op_r == "3" else 7.0 / 24.0)
    r_53 = r ** (5.0 / 3.0)

    q_ex, _ = q_hunter(udt)
    q_d = round(q_ex, 2)
    d_req = (q_d / (1.74 * r_53)) ** (3.0 / 8.0)

    print("\n[Paso 1] UD Totales y Caudal de Bajante (Pag. 7):")
    print("  Pisos conectados = {} - 1 = {} pisos".format(n_tot, n_con))
    print("  UDT = {:.1f} UD/piso * {} pisos = {:.0f} UD".format(ud_piso, n_con, udt))
    print("  Q = 0.1163 * ({:.0f})^0.6875 = {:.2f} L/s".format(udt, q_d))

    print("\n[Paso 2] Diametro de la Bajante (Pag. 8 y 11):")
    print("  D_BAR = [ Qd / (1.74 * r^(5/3)) ]^(3/8)")
    print("  D_BAR = [ {:.2f} / (1.74 * {:.5f}) ]^(3/8) = {:.2f}\"".format(q_d, r_53, d_req))
    if wc.lower() == "s":
        d_adop = 4.0
        print("  * OJO Pag.8: Del bano vengo con 4\" (WC) -> DEBO SEGUIR CON 4\"!")
    else:
        d_adop = 2.0 if d_req <= 2.0 else (3.0 if d_req <= 3.0 else 4.0)
        print("  * Sin WC (Pag.11): Se adopta diametro comercial D = {:.0f}\"".format(d_adop))
    d_in = float(input("Confirmar D_BAR (pulg) [{:.0f}]: ".format(d_adop)) or str(d_adop))

    vt_nom = 2.762 * ((q_d / d_in) ** (2.0 / 5.0))
    lt_p8 = 0.17 * (vt_nom ** 2)
    lt_nor = 10.0 * (d_in * 0.0254)
    # Con D_int de 4" = 107.7mm = 4.24" (como en Pag. 8: Vt=2.06 -> Lt=0.72)
    d_int_in = 107.70 / 25.4 if abs(d_in - 4.0) < 0.01 else d_in
    vt_int = 2.762 * ((q_d / d_int_in) ** (2.0 / 5.0))

    print("\n[Paso 3] Velocidad Terminal (Vt) y Longitud Total (Lt, Pag. 8-9):")
    print("  - Con D_nom = {:.0f}\" (Tabla Pag.9): Vt = 2.762*({:.2f}/{:.0f})^(2/5) = {:.2f} m/s".format(
        d_in, q_d, d_in, vt_nom))
    print("    Lt (0.17*Vt^2) = {:.2f} m | Lt_norma (10*D) = {:.3f} m".format(lt_p8, lt_nor))
    if abs(d_in - 4.0) < 0.01:
        print("  - Con D_int = 4.24\" (Pag.8): Vt = {:.2f} m/s -> Lt = 0.17*Vt^2 = {:.2f} m".format(
            vt_int, 0.17 * vt_int * vt_int))
    pausar()

def ventilacion_moody():
    print("\n=== 3. VENTILACION, REYNOLDS Y MOODY (PAG. 12 Y 13) ===")
    d_baj_in = float(input("Diametro bajante D_bajante (pulg, ej. 4, 3, 2): "))
    vt = float(input("Velocidad terminal Vt (m/s, ej. 2.32, 2.22, 1.99, 2.37, 2.17): "))
    r_a = 17.0 / 24.0
    d_baj_m = d_baj_in * 0.0254
    at_b = 0.25 * math.pi * d_baj_m * d_baj_m
    q_aire_m3 = vt * r_a * at_b
    q_aire_ls = round(q_aire_m3 * 1000.0, 2)
    d_v_calc = (q_aire_ls / (1.74 * (r_a ** (5.0 / 3.0)))) ** (3.0 / 8.0)
    d_v_com = 2.0 if d_v_calc <= 2.0 else (3.0 if d_v_calc <= 3.0 else 4.0)

    print("\n[Paso 1] Caudal de Aire y Diametro Ventilacion (Pag. 12):")
    print("  r_aire = 1 - 7/24 = 17/24 = 0.7083 | A_baj = {:.6f} m2".format(at_b))
    print("  Q_aire = {:.2f} * (17/24) * {:.6f} = {:.4f} m3/s = {:.2f} L/s".format(
        vt, at_b, q_aire_m3, q_aire_ls))
    print("  D_vent = [ {:.2f} / (1.74*(17/24)^(5/3)) ]^(3/8) = {:.3f}\" -> {:.0f}\"".format(
        q_aire_ls, d_v_calc, d_v_com))

    # Pag 13: D_int ventilacion: 3" = 0.07899m (3.10"), 2" = 0.05449m (2.15")
    d_int_def = 0.07899 if d_v_com == 3.0 else (0.05449 if d_v_com == 2.0 else 0.10770)
    d_v_m = float(input("D_int ventilacion (m) [{:.5f}]: ".format(d_int_def)) or str(d_int_def))
    nr = (vt * d_v_m) / 1.6e-5
    eps = 0.0015 / (d_v_m * 1000.0)
    print("\n[Paso 2] Numero de Reynolds y Monograma de Moody (Pag. 13):")
    print("  NR_aire = Vt * D_vent / 1.6e-5 = {:.2f}*{:.5f}/1.6e-5 = {:.2f}".format(vt, d_v_m, nr))
    print("  Rugosidad rel. eps = 0.0015 mm / {:.2f} mm = {:.2e}".format(d_v_m * 1000.0, eps))
    f_a = float(input("Factor de friccion f (Pag.13 usa 0.029) [0.029]: ") or "0.029")
    d_v_pulg = round(d_v_m / 0.0254, 2)
    le = 2.66 * (d_v_pulg ** 5) / (f_a * (q_aire_ls ** 2))
    le_nom = 2.66 * (d_v_com ** 5) / (f_a * (q_aire_ls ** 2))
    print("\n[Paso 3] Longitud Equivalente Maxima Le (Pag. 13):")
    print("  Con D_int = {:.2f}\": Le = 2.66*({:.2f})^5 / ({:.3f}*{:.2f}^2) = {:.1f} m".format(
        d_v_pulg, d_v_pulg, f_a, q_aire_ls, le))
    print("  Con D_nom = {:.2f}\": Le = {:.1f} m".format(d_v_com, le_nom))
    pausar()

def colectores_cajas():
    print("\n=== 4. RED 1ER PISO Y CAJAS DE INSPECCION (PAG. 14 A 19) ===")
    print("1: Tramo Colector 1er Piso o Entre Cajas (Pag. 15, 16 y 17)")
    print("2: Altura de Caja por Tiempo de Retencion (tR=20s y BL=0.30m, Pag. 18-19)")
    sub = input("Seleccione (1/2) [1]: ") or "1"
    if sub == "1":
        ud = float(input("UD acumuladas del tramo (ej. 91, 169, 286, 312, 624, 936): "))
        so = float(input("Pendiente S (en %, ej. 1) [1]: ") or "1") / 100.0
        q_ex, f_s = q_hunter(ud)
        q_d = round(q_ex, 2)
        d_teo = 1.55 * (((q_d / 1000.0) * 0.009 / math.sqrt(so)) ** (3.0 / 8.0))
        d_in_t = d_teo / 0.0254
        d_com = 4.0 if d_in_t <= 4.0 else 6.0
        # Pag 16 calcula Vo con D_nom 4" = 0.1016 m -> Vo=0.96 m/s, Qo=7.78 L/s
        d_m_nom = d_com * 0.0254
        vo = (1.0 / 0.009) * ((d_m_nom / 4.0) ** (2.0 / 3.0)) * math.sqrt(so)
        qo = vo * (0.25 * math.pi * d_m_nom * d_m_nom) * 1000.0
        print("\n[Paso 1] Caudal: Q = {} = {:.2f} L/s".format(f_s, q_d))
        print("[Paso 2] Diametro Manning: D = {:.3f} m = {:.2f}\" -> Adoptar {:.0f}\"".format(
            d_teo, d_in_t, d_com))
        print("[Paso 3] Tubo lleno (con D={:.4f}m, Pag.16):".format(d_m_nom))
        print("  Vo = {:.2f} m/s | Qo = {:.2f} L/s | Qd/Qo = {:.2f}".format(vo, qo, q_d / qo))
    else:
        q_c = float(input("Caudal que llega a la caja Q (L/s, ej. 5.5): "))
        tr = float(input("Tiempo de retencion tR (seg) [20]: ") or "20")
        b_c = float(input("Lado de caja cuadrada B (m) [0.60]: ") or "0.60")
        bl = float(input("Borde libre BL (m) [0.30]: ") or "0.30")
        vol_l = q_c * tr
        vol_m3 = vol_l / 1000.0
        hw = vol_m3 / (b_c * b_c)
        print("\n[Paso 1] Volumen: V = Q * tR = {:.2f} * {:.0f} = {:.1f} L = {:.3f} m3".format(
            q_c, tr, vol_l, vol_m3))
        print("[Paso 2] Altura lamina: hw = V / AT = {:.3f} / {:.2f}^2 = {:.2f} m ({:.0f} cm)".format(
            vol_m3, b_c, hw, hw * 100.0))
        print("[Paso 3] Con Borde Libre: H_caja = {:.2f} + {:.2f} = {:.2f} m".format(hw, bl, hw + bl))
    pausar()

def lluvias_cuaderno():
    print("\n=== 5. AGUAS LLUVIAS EDIFICIO (PAG. 19 Y 20) ===")
    a_m2 = float(input("Area de cubierta A (m2, ej. 50): "))
    i_mm = float(input("Intensidad de lluvia i (mm/hr, ej. 120): "))
    c_es = float(input("Coeficiente escorrentia C (ej. 0.95) [0.95]: ") or "0.95")
    rw = 7.0 / 24.0
    q_all = c_es * (i_mm / 3600.0) * a_m2
    q_red = round(q_all, 2)
    d_ball = (q_red / (1.74 * (rw ** (5.0 / 3.0)))) ** (3.0 / 8.0)
    print("\n[Paso 1] Caudal de Aguas Lluvias (Q = C * i * A):")
    print("  Q_ALL = {:.2f} * ({:.1f}/3600) * {:.1f} = {:.2f} L/s".format(c_es, i_mm, a_m2, q_red))
    print("\n[Paso 2] Diametro Bajante Aguas Lluvias (Pag. 20):")
    print("  D_BALL = [ {:.2f} / (1.74 * (7/24)^(5/3)) ]^(3/8) = {:.2f}\"".format(q_red, d_ball))
    pausar()

def menu():
    while True:
        print("\n==============================")
        print(" PARCIAL CUADERNO (WHATSAPP)  ")
        print("==============================")
        print("1. Ramal Apto Tipo (Pag 1-6)")
        print("2. Bajantes BAR 1..5 (Pag 6-11)")
        print("3. Ventilacion+Moody(Pag 12-13)")
        print("4. Red 1er Piso/Caja(Pag 14-19)")
        print("5. Aguas Lluvias (Pag 19-20)")
        print("0. Salir")
        op = input("Opcion: ")
        if op == "1":
            tramo_apto()
        elif op == "2":
            bajantes_edificio()
        elif op == "3":
            ventilacion_moody()
        elif op == "4":
            colectores_cajas()
        elif op == "5":
            lluvias_cuaderno()
        elif op == "0":
            break

menu()

import math

def pausar():
    input("\n[EXE] para continuar...")

def rel_hidraulicas_circ(q_ratio):
    if q_ratio <= 0:
        return 0.0, 0.0, 0.0
    if q_ratio >= 1.0:
        return 1.0, 1.0, 1.0
    lo, hi = 0.01, 2.0 * math.pi - 0.01
    for _ in range(45):
        mid = 0.5 * (lo + hi)
        a_r = (mid - math.sin(mid)) / (2.0 * math.pi)
        rh_r = 1.0 - math.sin(mid) / mid
        if a_r * (rh_r ** (2.0 / 3.0)) < q_ratio:
            lo = mid
        else:
            hi = mid
    th = 0.5 * (lo + hi)
    yw_d = 0.5 * (1.0 - math.cos(0.5 * th))
    rhr_rho = 1.0 - math.sin(th) / th
    return yw_d, rhr_rho, rhr_rho ** (2.0 / 3.0)

def tabla_pvc_ud():
    print("\n--- TABLAS DEL CUADERNO (NTC 1500 / PARCIAL) ---")
    print("1) Unidades de Descarga (UD) p/ Parcial (Pag. 3 y 8):")
    print("   WC = 3 UD | Sifon Piso (SP) = 1 UD | Lavamanos (LM) = 1 UD")
    print("   Ducha (DCH) = 2 UD | Lavaplatos (LP) = 2 UD")
    print("   Lavadora (LVDR) = 2 UD | Lavadero (LVR) = 2 UD")
    print("\n2) Tuberia Sanitaria y Aguas Lluvias PVC (Pag. 5):")
    print("   Nom  | D_ext(mm) | Esp(mm) | D_int(mm) | D_int(m)")
    print("   1.5\" |   48.26   |   2.79  |   42.68   | 0.04268")
    print("   2.0\" |   60.33   |   2.92  |   54.49   | 0.05449")
    print("   3.0\" |   82.55   |   3.18  |   76.19   | 0.07619 (Vent=78.99)")
    print("   4.0\" |  114.30   |   3.30  |  107.70   | 0.10770 (Nom=0.1016)")
    print("   6.0\" |  168.28   |   4.12  |  160.04   | 0.16004")
    pausar()

def caudal_sanitario():
    print("\n=== PASO 1: CAUDAL DE DISENO RESIDUAL (Q) ===")
    print("1: Por Unidades de Descarga (UD - Hunter Modificado NTC 1500)")
    print("2: Por Factor de Simultaneidad (Fs = 1/sqrt(n-1))")
    print("3: Ver Tabla de UD por aparato y Diametros PVC del cuaderno")
    m = input("Metodo (1/2/3) [1]: ") or "1"
    if m == "3":
        tabla_pvc_ud()
        return

    if m == "1":
        print("Nota Bajante: El 1er piso NO se conecta a la bajante")
        print("  (Ej. Edificio 14 pisos -> se toman 13 pisos: UDT = UD_piso * 13)")
        ud_piso = float(input("UD acumuladas (o UD por piso): "))
        n_p = int(input("Multiplicar por num. de pisos conectados [1]: ") or "1")
        ud = ud_piso * n_p
        q1 = 0.1163 * (ud ** 0.6875)
        q2 = 0.074 * (ud ** 0.7504)
        q3 = 0.074 * (ud ** 0.7501)
        print("\n[Paso 1.1] UD Totales = {:.1f} * {} = {:.1f} UD".format(ud_piso, n_p, ud))
        print("[Paso 1.2] Rango 3 < UD <= 240:")
        print("  Q = 0.1163 * ({:.1f})^0.6875 = {:.3f} L/s ({:.6f} m3/s)".format(
            ud, q1, q1 / 1000.0))
        print("[Paso 1.3] Rango 240 < UD < 1000:")
        print("  Q = 0.074 * ({:.1f})^0.7504 = {:.3f} L/s (con 0.7501: {:.3f} L/s)".format(
            ud, q2, q3))
        print("  => USAR Q = {:.3f} L/s".format(q1 if ud <= 240 else q2))
    else:
        n_ap = float(input("Numero total de aparatos (n >= 2): "))
        sum_q = float(input("Suma de caudales instalados Sum(q_ap) (L/s): "))
        k2 = float(input("Factor K2 [1.0]: ") or "1.0")
        fs = 1.0 / math.sqrt(n_ap - 1.0) if n_ap > 1 else 1.0
        qd = sum_q * fs * k2
        print("\n[Paso 1.1] Fs = 1/sqrt(n-1) = 1/sqrt({:.0f}-1) = {:.4f}".format(n_ap, fs))
        print("[Paso 1.2] Qd = Sum(q)*Fs*K2 = {:.3f}*{:.4f}*{:.2f} = {:.4f} L/s".format(
            sum_q, fs, k2, qd))
    pausar()

def ramal_colector():
    print("\n=== PASO 2: RAMALES HORIZONTALES Y COLECTORES ===")
    q_ls = float(input("Caudal de diseno Q (L/s, 0=calcular con UD): ") or "0")
    if q_ls <= 0:
        ud = float(input("Unidades de Descarga (UD): "))
        q_ls = 0.1163 * (ud ** 0.6875) if ud <= 240 else 0.074 * (ud ** 0.7504)
        print("  -> Q calculado = {:.3f} L/s".format(q_ls))
    so_pct = float(input("Pendiente So (en %, ej: 1 o 2): "))
    so = so_pct / 100.0 if so_pct >= 0.2 else so_pct
    n = float(input("Coef. Manning n (PVC=0.009) [0.009]: ") or "0.009")
    wc = input("Recibe WC o viene de tuberias de 4\"? (s/n) [s]: ") or "s"

    q_m3 = q_ls / 1000.0
    d_teo_m = 1.55 * ((q_m3 * n / math.sqrt(so)) ** (3.0 / 8.0))
    d_teo_mm = d_teo_m * 1000.0
    d_teo_in = d_teo_mm / 25.4

    print("\n[Paso 2.1] Diametro Teorico por Manning Invertido:")
    print("  D_teo = 1.55 * (Q * n / So^0.5)^(3/8)")
    print("  D_teo = 1.55 * ({:.6f}*{:.3f} / {:.4f}^0.5)^(3/8)".format(q_m3, n, so))
    print("  => D_teo = {:.4f} m = {:.2f} mm ({:.2f} pulg)".format(
        d_teo_m, d_teo_mm, d_teo_in))
    print("  Diametros internos PVC cuaderno (mm): 1.5\"=42.68, 2\"=54.49,")
    print("  3\"=76.19, 4\"=107.70 (o nominal 4\"=101.6), 6\"=160.04")
    d_def = "107.7" if (wc.lower() == "s" and d_teo_mm < 107.7) else "{:.2f}".format(d_teo_mm)
    d_com_mm = float(input("Diametro interno elegido D (mm) [{}]: ".format(d_def)) or d_def)
    d_m = d_com_mm / 1000.0
    pausar()

    vo = (1.0 / n) * ((d_m / 4.0) ** (2.0 / 3.0)) * math.sqrt(so)
    ao = 0.25 * math.pi * d_m * d_m
    qo_m3 = vo * ao
    qo_ls = qo_m3 * 1000.0
    rho_o = d_m / 4.0

    print("\n[Paso 2.2] Parametros a Tubo Lleno (Vo, Ao, Qo, RHo):")
    print("  D = {:.5f} m, RHo = D/4 = {:.5f} m".format(d_m, rho_o))
    print("  Vo = (1/n)*(D/4)^(2/3)*So^(1/2) = {:.3f} m/s".format(vo))
    print("  Ao = pi*D^2/4 = {:.6f} m2 -> Qo = Vo*Ao = {:.3f} L/s".format(ao, qo_ls))

    q_qo = q_ls / qo_ls
    # Ecuacion empirica directa del cuaderno (Pag. 1)
    yn_emp_d = 0.858451597 * (q_qo ** 0.589682401)
    yn_emp_mm = d_com_mm * yn_emp_d
    yw_d_c, rhr_rho_c, vr_vo_c = rel_hidraulicas_circ(q_qo)

    print("\n[Paso 2.3] Relaciones Hidraulicas Reales y Fuerza Tractiva:")
    print("  Relacion Q / Qo = {:.3f} / {:.3f} = {:.4f}".format(q_ls, qo_ls, q_qo))
    print("  Ec. Cuaderno Pag.1: yn/D = 0.85845*(Q/Qo)^0.58968 = {:.3f} (yn={:.2f} mm)".format(
        yn_emp_d, yn_emp_mm))
    print("  Valores de tabla circular (Enter=usar calculado o ingrese de tabla):")
    yw_d = float(input("  yw/D (d/D) [{:.3f}]: ".format(yw_d_c)) or str(yw_d_c))
    rhr_rho = float(input("  RHr/RHo (R/Ro) [{:.3f}]: ".format(rhr_rho_c)) or str(rhr_rho_c))
    vr_vo = float(input("  VR/Vo (V/Vo) [{:.3f}]: ".format(vr_vo_c)) or str(vr_vo_c))

    yw_mm = yw_d * d_com_mm
    rhr = rhr_rho * rho_o
    vr = vr_vo * vo
    tau_o = 1000.0 * rhr * so

    print("\n--- RESULTADOS Y VERIFICACION (NTC 1500) ---")
    print("  yw = {:.2f} mm (yw/D = {:.3f} <= 0.70-0.75) -> {}".format(
        yw_mm, yw_d, "CUMPLE" if yw_d <= 0.75 else "NO CUMPLE"))
    print("  VR = {:.3f}*{:.3f} = {:.3f} m/s | RHr = {:.3f}*{:.5f} = {:.5f} m".format(
        vr_vo, vo, vr, rhr_rho, rho_o, rhr))
    print("  Fuerza Tractiva tau_o = 1000 * RHr * So = {:.4f} kgf/m2".format(tau_o))
    if tau_o >= 0.15:
        print("  ESTADO: CUMPLE AUTOLIMPIEZA (tau_o >= 0.15 kgf/m2).")
    else:
        so_req = 0.15 / (1000.0 * rhr) if rhr > 0 else 0
        print("  ALERTA: tau_o < 0.15 kgf/m2! Subir pendiente So (ej. de 1% a 2%).")
        print("  So min p/ tau_o=0.15 (a igual RHr) >= {:.4f} ({:.2f}%)".format(
            so_req, so_req * 100.0))
    pausar()

def cotas_cajas():
    print("\n=== PASO 5: CAJAS DE INSPECCION, RETENCION Y COTAS ===")
    print("1: Calculo de Cotas (Rasante, Clave, Batea) entre Cajas/Pozo")
    print("2: Altura de Caja por Tiempo de Retencion (tR=20s y BL=0.30m, Pag.18)")
    sub = input("Sub-opcion (1/2) [1]: ") or "1"

    if sub == "1":
        cr_ent = float(input("Cota Rasante Caja 1 CR1 (m): "))
        cc_ent = float(input("Cota Clave salida Caja 1 CC_ent (m): "))
        d_mm = float(input("Diametro tuberia D (mm): "))
        l_tr = float(input("Longitud tramo L (m): "))
        so_pct = float(input("Pendiente So (% o m/m): "))
        cr_sal = float(input("Cota Rasante Caja 2 CR2 (m): "))

        so = so_pct / 100.0 if so_pct >= 0.2 else so_pct
        d_m = d_mm / 1000.0
        cb_ent = cc_ent - d_m
        h_ent = cr_ent - cb_ent
        caida = l_tr * so
        cc_sal = cc_ent - caida
        cb_sal = cc_sal - d_m
        h_sal = cr_sal - cb_sal

        print("\n[Paso 5.1] Caja 1 (Inicio): CC={:.3f}, CB=CC-D={:.3f}, h1=CR-CB={:.3f} m".format(
            cc_ent, cb_ent, h_ent))
        print("  Estructura 1: {}".format("CAJA (h<=1.50m)" if h_ent <= 1.50 else "POZO (h>1.50m)"))
        print("\n[Paso 5.2] Caja 2 (Llegada): Caida L*So = {:.3f} m".format(caida))
        print("  CC_lleg={:.3f}, CB_lleg={:.3f}, h2=CR2-CB={:.3f} m".format(cc_sal, cb_sal, h_sal))
        print("  Estructura 2: {}".format("CAJA (h<=1.50m)" if h_sal <= 1.50 else "POZO (h>1.50m)"))
        print("  Conexion Batea->Clave: CC_nuevo_tramo = CB_lleg = {:.3f} m".format(cb_sal))
    else:
        q_ls = float(input("Caudal que llega a la caja Q (L/s, ej. 5.5): "))
        tr_s = float(input("Tiempo de retencion tR (seg) [20]: ") or "20")
        b_c = float(input("Lado de la caja cuadrada B (m, ej. 0.60) [0.60]: ") or "0.60")
        bl = float(input("Borde libre BL (m) [0.30]: ") or "0.30")
        vol_l = q_ls * tr_s
        vol_m3 = vol_l / 1000.0
        at_c = b_c * b_c
        hw = vol_m3 / at_c
        h_tot = hw + bl
        print("\n[Paso 1] Volumen retenido (V = Q * tR):")
        print("  V = {:.2f} L/s * {:.1f} s = {:.1f} Litros = {:.4f} m3".format(
            q_ls, tr_s, vol_l, vol_m3))
        print("\n[Paso 2] Altura de lamina de agua (hw = V / AT) y Borde Libre:")
        print("  AT = {:.2f} * {:.2f} = {:.4f} m2".format(b_c, b_c, at_c))
        print("  hw = {:.4f} / {:.4f} = {:.3f} m ({:.1f} cm)".format(vol_m3, at_c, hw, hw * 100.0))
        print("  H_total = hw + BL = {:.3f} + {:.2f} = {:.3f} m".format(hw, bl, h_tot))
    pausar()

def menu():
    while True:
        print("\n==============================")
        print("  RED SANITARIA (NTC 1500)    ")
        print("==============================")
        print("1. Paso 1: Caudal y Tablas UD")
        print("2. Paso 2: Ramales y Fuerza Tr")
        print("3. Paso 5: Cajas, Retenc/Cotas")
        print("0. Salir")
        op = input("Opcion: ")
        if op == "1":
            caudal_sanitario()
        elif op == "2":
            ramal_colector()
        elif op == "3":
            cotas_cajas()
        elif op == "0":
            break

menu()

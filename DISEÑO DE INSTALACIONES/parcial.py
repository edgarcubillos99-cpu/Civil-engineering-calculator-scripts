import math

def pausar():
    input("\n[EXE] para continuar...")

def rel_circ(q_ratio):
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

def prac_21_sanitaria():
    print("\n=== 2.1 DISENO DE LA RED SANITARIA (1.0 PTO) ===")
    n_ap = float(input("Num. aparatos en el tramo/piso n (0 si ya tiene Qd): "))
    if n_ap >= 2:
        sum_q = float(input("Suma caudales aparatos Sum(q_ap) (L/s): "))
        k2 = float(input("Factor K2 [1.0]: ") or "1.0")
        fs = 1.0 / math.sqrt(n_ap - 1.0)
        qd = sum_q * fs * k2
        print("\n[Paso 1] Caudal por Factor de Simultaneidad (Fs):")
        print("  Fs = 1/sqrt(n-1) = 1/sqrt({:.0f}-1) = {:.4f}".format(n_ap, fs))
        print("  Qd = Sum(q)*Fs*K2 = {:.3f}*{:.4f}*{:.2f} = {:.3f} L/s".format(
            sum_q, fs, k2, qd))
    else:
        qd = float(input("Caudal de diseno del ramal Qd (L/s): "))

    so_p = float(input("Pendiente del ramal So (%, ej. 1 o 2) [1.0]: ") or "1.0")
    so = so_p / 100.0 if so_p >= 0.2 else so_p
    n = float(input("Manning n (PVC=0.009) [0.009]: ") or "0.009")
    wc = input("Recibe descarga de inodoro WC? (s/n) [s]: ") or "s"

    q_m3 = qd / 1000.0
    d_teo = 1.55 * ((q_m3 * n / math.sqrt(so)) ** (3.0 / 8.0))
    print("\n[Paso 2] Dimensionamiento de Ramal Horizontal (Manning Inv):")
    print("  D_teo = 1.55*(Q*n/So^0.5)^(3/8) = {:.4f} m ({:.1f} mm = {:.2f}\")".format(
        d_teo, d_teo * 1000.0, d_teo * 1000.0 / 25.4))
    if wc.lower() == "s":
        print("  * Criterio WC (NTC 1500): Exige D >= 4\" (107 mm interno PVC).")
    d_def = "107" if (wc.lower() == "s" and d_teo * 1000.0 < 107.0) else "{:.1f}".format(d_teo * 1000.0)
    d_mm = float(input("Diam. interno comercial elegido D (mm) [{}]: ".format(d_def)) or d_def)
    d_m = d_mm / 1000.0

    vo = (1.0 / n) * ((d_m / 4.0) ** (2.0 / 3.0)) * math.sqrt(so)
    ao = 0.25 * math.pi * d_m * d_m
    qo_ls = vo * ao * 1000.0
    yw_d, rhr_rho, vr_vo = rel_circ(qd / qo_ls)
    rhr = rhr_rho * (d_m / 4.0)
    tau_o = 1000.0 * rhr * so

    print("\n[Paso 3] Parametros Reales y Autolimpieza (tau_o):")
    print("  Vo = {:.3f} m/s, Qo = {:.3f} L/s -> Q/Qo = {:.4f}".format(vo, qo_ls, qd / qo_ls))
    print("  1) Ocupacion: yw/D = {:.3f} ({:.1f}%) <= 0.75 -> {}".format(
        yw_d, yw_d * 100.0, "CUMPLE" if yw_d <= 0.75 else "NO CUMPLE"))
    print("  2) Fuerza Tractiva: RHr = {:.5f} m -> tau_o = 1000*RHr*So = {:.3f} kgf/m2".format(
        rhr, tau_o))
    print("     Criterio tau_o >= 0.12 (y 0.15) kgf/m2 -> {}".format(
        "CUMPLE" if tau_o >= 0.12 else "NO CUMPLE (aumentar So)"))
    pausar()

    print("\n[Paso 4] Bajante Sanitaria de Edificio (BAR):")
    q_bar = float(input("Caudal acumulado en la bajante Q_bar (L/s) [{:.2f}]: ".format(qd)) or str(qd))
    d_bar_in = float(input("Diametro adoptado bajante D_bar (pulg, WC->4) [4]: ") or "4")
    d_bar_m = float(input("Diametro interno D_bar (m, 4\" PVC=0.107) [0.107]: ") or "0.107")
    vt = 2.76 * ((q_bar / d_bar_in) ** (2.0 / 5.0))
    lt_1 = 0.10 * (vt ** 2)
    lt_2 = 10.0 * d_bar_m
    print("  Vt = 2.76 * (Q_bar / D_bar)^(2/5) = 2.76*({:.3f}/{:.1f})^(2/5) = {:.2f} m/s".format(
        q_bar, d_bar_in, vt))
    print("  LT = 0.10 * (Vt)^2 = 0.10*({:.2f})^2 = {:.2f} m (o 10*D = {:.2f} m)".format(
        vt, lt_1, lt_2))
    pausar()

def prac_22_ventilacion():
    print("\n=== 2.2 DISENO DEL SISTEMA DE VENTILACION (1.0 PTO) ===")
    vt = float(input("Velocidad terminal en bajante Vt (m/s, ej. 2.22): "))
    d_bar_m = float(input("Diam. interno de la bajante D_bar (m, 4\"=0.107) [0.107]: ") or "0.107")
    r_a = float(input("Relacion area libre de aire r_aire (17/24=0.7083) [0.70833]: ") or "0.70833")

    at_m2 = 0.25 * math.pi * d_bar_m * d_bar_m
    q_aire_ls = vt * r_a * at_m2 * 1000.0
    print("\n[Paso 1] Caudal de Aire Arrastrado (Q_aire):")
    print("  AT = pi*({:.4f})^2/4 = {:.6f} m2".format(d_bar_m, at_m2))
    print("  Q_aire = Vt * r_aire * AT = {:.2f} * {:.4f} * {:.6f} * 1000".format(vt, r_a, at_m2))
    print("  => Q_aire = {:.3f} L/s".format(q_aire_ls))

    d_ven = float(input("\nDiametro columna de ventilacion D_ven (pulg) [3]: ") or "3")
    f_a = float(input("Factor de friccion de aire en PVC f [0.026]: ") or "0.026")
    n_pisos = int(input("Numero de pisos del edificio [4]: ") or "4")
    le = 2.66 * (d_ven ** 5) / (f_a * (q_aire_ls ** 2))

    print("\n[Paso 2] Dimensionamiento de Columna de Ventilacion (D_ven):")
    print("  Le = 2.66 * D_ven^5 / (f * Q_aire^2)")
    print("  Le = 2.66 * ({:.1f})^5 / ({:.3f} * ({:.3f})^2) = {:.2f} m".format(
        d_ven, f_a, q_aire_ls, le))
    print("  * Conexion Intermedia ({} pisos): Conectar columna de ventilacion".format(n_pisos))
    print("    a la bajante residual CADA 3 PISOS mediante tubos de alivio en Y.")
    pausar()

def prac_23_lluvias():
    print("\n=== 2.3 DISENO DEL SISTEMA DE AGUAS LLUVIAS (1.0 PTO) ===")
    i_pulg = float(input("Intensidad de lluvia I (pulg/hr, 0 p/ ingresar mm/hr) [5.87]: ") or "5.87")
    if i_pulg > 0:
        i_mm = i_pulg * 25.4
    else:
        i_mm = float(input("Intensidad de lluvia I (mm/hr): "))
    c_esc = float(input("Coef. escorrentia cubierta C [0.90]: ") or "0.90")
    a_cub = float(input("Area total de cubierta A_cubierta (m2): "))
    n_bal = int(input("Numero de bajantes de agua lluvia (N_BAL) [2]: ") or "2")

    i_ls_m2 = i_mm / 3600.0
    ci = c_esc * i_ls_m2
    q_tot = ci * a_cub
    a_sec = a_cub / float(n_bal)
    q_sec = q_tot / float(n_bal)

    print("\n[Paso 1] Caudal de Diseno de Cubierta (Q_lluvias):")
    print("  I = {:.2f} mm/hr -> i = {:.2f}/3600 = {:.6f} L/(s*m2)".format(i_mm, i_mm, i_ls_m2))
    print("  Q_lluvias = C * i * A_cub = {:.2f} * {:.6f} * A_cub = {:.5f} * A_cub".format(
        c_esc, i_ls_m2, ci))
    print("  Para A_cub = {:.2f} m2 -> Q_lluvias_tot = {:.3f} L/s".format(a_cub, q_tot))

    r_w = 7.0 / 24.0
    r_53 = r_w ** (5.0 / 3.0)
    d_bal_req = (q_sec / (1.737 * r_53)) ** (3.0 / 8.0)
    print("\n[Paso 2] Dimensionamiento de Bajantes de Aguas Lluvias (BAL):")
    print("  Por cada bajante ({} BAL): A_sector = {:.2f} m2 -> Q_sector = {:.3f} L/s".format(
        n_bal, a_sec, q_sec))
    print("  D_BAL = [ Q_sector / (1.737 * r^(5/3)) ]^(3/8)")
    print("  D_BAL = [ {:.3f} / (1.737 * {:.5f}) ]^(3/8) = {:.2f} pulg".format(
        q_sec, r_53, d_bal_req))
    print("  -> Adoptar diametro comercial PVC de 3\" o 4\" (Q_max 3\"=4.14 L/s, 4\"=8.79 L/s).")
    pausar()

    print("\n[Paso 3] Colector Horizontal de Salida a Caja de Inspeccion:")
    q_col = float(input("Caudal del colector horizontal Q_col (L/s) [{:.3f}]: ".format(q_tot)) or str(q_tot))
    so_p = float(input("Pendiente colector So (%, entre 1% y 2%) [1.0]: ") or "1.0")
    so = so_p / 100.0 if so_p >= 0.2 else so_p
    n = 0.009
    d_teo_m = 1.55 * (((q_col / 1000.0) * n / math.sqrt(so)) ** (3.0 / 8.0))
    print("  D_teo (Manning Inv) = {:.4f} m ({:.1f} mm = {:.2f}\")".format(
        d_teo_m, d_teo_m * 1000.0, d_teo_m * 1000.0 / 25.4))
    d_col_mm = float(input("Diam. interno comercial colector D (mm, 4\"=107, 6\"=154) [107]: ") or "107")
    d_m = d_col_mm / 1000.0
    vo = (1.0 / n) * ((d_m / 4.0) ** (2.0 / 3.0)) * math.sqrt(so)
    qo_ls = vo * (0.25 * math.pi * d_m * d_m) * 1000.0
    yw_d, rhr_rho, _ = rel_circ(q_col / qo_ls)
    rhr = rhr_rho * (d_m / 4.0)
    tau_o = 1000.0 * rhr * so
    print("  Vo = {:.3f} m/s, Qo = {:.3f} L/s -> yw/D = {:.3f} (<=0.75)".format(vo, qo_ls, yw_d))
    print("  Fuerza tractiva tau_o = 1000*{:.5f}*{:.4f} = {:.3f} kgf/m2 (>=0.12 kgf/m2)".format(
        rhr, so, tau_o))
    print("  * Entrega a Caja de Inspeccion Principal de 60 x 60 cm2 con")
    print("    empalme hidraulico tipo Cota Batea a Cota Clave.")
    pausar()

def indice_ejercicios_inst():
    print("\n=== INDICE DE TEMAS/EJERCICIOS Y FUNCION QUE LOS RESUELVE ===")
    items = [
        ("Paso 1", "Caudal residual por UD (NTC 1500) o Factor Simultaneidad Fs",
         "redsan.py -> Op 1: caudal_sanitario()"),
        ("Paso 2", "Ramales horizontales: Manning Inv, Tubo lleno, yw/D y Fuerza Tractiva",
         "redsan.py -> Op 2: ramal_colector()"),
        ("Paso 3", "Bajantes sanitarias (Stacks): r=7/24, Q_bar, D_bar, Vt y LT",
         "bajvent.py -> Op 1: diseno_bajante()"),
        ("Paso 4", "Ventilacion y columna de aire: Q_aire, hF_aire y Longitud max Le",
         "bajvent.py -> Op 2: ventilacion_aire()"),
        ("Paso 5", "Colectores exteriores, Cajas (<=1.5m) vs Pozos (>1.5m), Cotas CC y CB",
         "redsan.py -> Op 3: cotas_cajas()"),
        ("Par 1.1", "Ecuaciones y parametros minimos Agua Potable (Hazen, Flamant, Bernoulli)",
         "aguapot.py -> Op 1: tramo_agua_pot() y Op 2 (Sub 1): teoria_parcial()"),
        ("Par 1.2", "Casos de instalacion de Valvulas Reguladoras de Presion (VRP)",
         "aguapot.py -> Op 2 (Sub 2): teoria_parcial()"),
        ("Par 1.3", "Relaciones de areas (rw=7/24, r_aire=17/24) y Long. Terminal LT",
         "aguapot.py -> Op 2 (Sub 3): teoria_parcial()"),
        ("Par 1.4", "Area maxima de drenaje A_max para bajante de 3\" de aguas lluvias",
         "bajvent.py -> Op 3: bajante_lluvias()"),
        ("Par 2.1", "Practico 2.1: Diseno Red Sanitaria (Fs, Ramal, tau_o y Bajante 4 pisos)",
         "parcial.py -> Op 1: prac_21_sanitaria()"),
        ("Par 2.2", "Practico 2.2: Diseno Sistema de Ventilacion (Q_aire, Le, alivio c/3 pisos)",
         "parcial.py -> Op 2: prac_22_ventilacion()"),
        ("Par 2.3", "Practico 2.3: Diseno Aguas Lluvias (Q_cubierta, BAL y Colector a Caja 60x60)",
         "parcial.py -> Op 3: prac_23_lluvias()")
    ]
    for i, (cod, desc, sol) in enumerate(items, 1):
        print("\n[{}] {}".format(cod, desc))
        print("  -> " + sol)
        if i % 3 == 0:
            pausar()
    pausar()

def menu():
    while True:
        print("\n==============================")
        print(" PARCIAL INSTALACIONES HIDR/S ")
        print("==============================")
        print("1. Practico 2.1: Red Sanitaria")
        print("2. Practico 2.2: Ventilacion")
        print("3. Practico 2.3: Aguas Lluvias")
        print("4. Indice de Temas y Funciones")
        print("0. Salir")
        op = input("Opcion: ")
        if op == "1":
            prac_21_sanitaria()
        elif op == "2":
            prac_22_ventilacion()
        elif op == "3":
            prac_23_lluvias()
        elif op == "4":
            indice_ejercicios_inst()
        elif op == "0":
            break

menu()

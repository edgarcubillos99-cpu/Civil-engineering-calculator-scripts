import math

def pausar():
    input("\n[EXE] para continuar...")

def pedir_r():
    print("Relacion de ocupacion de agua r (Ac/AT, Pag. 7):")
    print("  1: r = 7/24 (0.29167 -> 29.1% agua, 70.8% aire)")
    print("  2: r = 1/3  (0.33333 -> 33.3% agua, 66.7% aire)")
    print("  3: r = 1/4  (0.25000 -> 25.0% agua, 75.0% aire)")
    print("  4: Ingresar otro valor de r")
    op = input("Seleccione (1-4) [1]: ") or "1"
    if op == "2":
        return 1.0 / 3.0, "1/3"
    elif op == "3":
        return 0.25, "1/4"
    elif op == "4":
        v = float(input("Valor de r (ej. 0.2917): "))
        return v, "{:.4f}".format(v)
    return 7.0 / 24.0, "7/24"

def diseno_bajante():
    print("\n=== PASO 3: DISENO DE BAJANTES SANITARIAS (STACKS) ===")
    print("1: Calcular Diametro requerido (dado Q_baj o UD)")
    print("2: Calcular Capacidad Q_max (dado D_baj en pulgadas)")
    modo = input("Modo (1/2) [1]: ") or "1"
    r, r_str = pedir_r()
    r_aire = 1.0 - r
    r_53 = r ** (5.0 / 3.0)

    if modo == "1":
        q_ls = float(input("Caudal Q_bar (L/s, 0=calcular con UD): ") or "0")
        if q_ls <= 0:
            ud_p = float(input("UD por piso (o UD totales): "))
            n_p = int(input("Num. pisos conectados (OJO: N_pisos - 1) [1]: ") or "1")
            ud = ud_p * n_p
            q_ls = 0.1163 * (ud ** 0.6875) if ud <= 240 else 0.074 * (ud ** 0.7504)
            print("  UDT = {:.1f} -> Q = {:.2f} L/s".format(ud, q_ls))
        d_req_174 = (q_ls / (1.74 * r_53)) ** (3.0 / 8.0)
        d_req_1737 = (q_ls / (1.737 * r_53)) ** (3.0 / 8.0)
        print("\n[Paso 3.1] Diametro requerido de Bajante (Pag. 7 y 8):")
        print("  r = {} = {:.5f} -> r^(5/3) = {:.5f}".format(r_str, r, r_53))
        print("  D_req = [ Q / (1.74 * r^(5/3)) ]^(3/8)")
        print("  D_req (con 1.74)  = {:.2f} pulg".format(d_req_174))
        print("  D_req (con 1.737) = {:.2f} pulg".format(d_req_1737))
        print("  * OJO: Si recibe banos con WC (4\"), debe seguir en 4\" (no menos).")
        d_def = "4" if d_req_174 <= 4.0 else str(int(math.ceil(d_req_174)))
        d_in = float(input("Diametro comercial adoptado D_bar (pulg) [{}]: ".format(d_def)) or d_def)
    else:
        d_in = float(input("Diametro de la bajante D_bar (pulg): "))
        d_83 = d_in ** (8.0 / 3.0)
        q_max = 1.737 * r_53 * d_83
        q_max_174 = 1.74 * r_53 * d_83
        print("\n[Paso 3.1] Capacidad maxima Q_bar:")
        print("  Q_bar (1.737) = {:.3f} L/s | Q_bar (1.74) = {:.3f} L/s".format(q_max, q_max_174))
        q_ls = float(input("Caudal de trabajo p/ Vel. Terminal (L/s) [{:.2f}]: ".format(q_max)) or str(q_max))

    # Diametros internos reales del cuaderno (Pag. 5)
    d_int_map = {1.5: 42.68, 2.0: 54.49, 3.0: 76.19, 4.0: 107.70, 6.0: 160.04}
    d_mm_sug = d_int_map.get(d_in, d_in * 25.4)
    d_mm_int = float(input("D_int real PVC (mm, Pag.5 {}mm o nom {:.1f}mm) [{}]: ".format(
        d_mm_sug, d_in * 25.4, d_mm_sug)) or str(d_mm_sug))
    d_in_int = d_mm_int / 25.4

    # Velocidad terminal con D nominal (Pag. 9) y con D_int (Pag. 8)
    vt_nom = 2.762 * ((q_ls / d_in) ** (2.0 / 5.0))
    vt_int = 2.762 * ((q_ls / d_in_int) ** (2.0 / 5.0))

    print("\n[Paso 3.2] Velocidad Terminal (Vt) y Longitud Terminal (Lt, Pag. 8-9):")
    print("  a) Usando D_nominal = {:.2f}\" (como en Tabla Pag. 9):".format(d_in))
    print("     Vt = 2.762 * ({:.2f}/{:.2f})^(2/5) = {:.2f} m/s".format(q_ls, d_in, vt_nom))
    print("     Lt (parcial 0.17*Vt^2) = {:.2f} m | Lt (0.10*Vt^2) = {:.2f} m".format(
        0.17 * vt_nom * vt_nom, 0.10 * vt_nom * vt_nom))
    print("  b) Usando D_interno = {:.2f} mm = {:.2f}\" (como en Pag. 8):".format(d_mm_int, d_in_int))
    print("     Vt = 2.762 * ({:.2f}/{:.2f})^(2/5) = {:.2f} m/s".format(q_ls, d_in_int, vt_int))
    print("     Lt (parcial 0.17*Vt^2) = {:.2f} m | Lt (0.10*Vt^2) = {:.2f} m".format(
        0.17 * vt_int * vt_int, 0.10 * vt_int * vt_int))
    print("  c) Segun Norma (10 * D_bar): 10*{:.4f}m = {:.3f} m (con D_int={:.3f} m)".format(
        d_in * 0.0254, 10.0 * d_in * 0.0254, 10.0 * d_mm_int / 1000.0))
    pausar()

def ventilacion_aire():
    print("\n=== PASO 4: SISTEMA DE VENTILACION (PAG. 12 Y 13) ===")
    vt = float(input("Velocidad terminal Vt (m/s, 0=calcular con Q y D): ") or "0")
    d_baj_in = float(input("Diametro bajante D_bar (pulg, ej. 4): "))
    if vt <= 0:
        q_ls = float(input("Caudal agua en bajante Q_bar (L/s): "))
        vt = 2.762 * ((q_ls / d_baj_in) ** (2.0 / 5.0))
    d_nom_m = d_baj_in * 0.0254
    d_baj_m = float(input("Diam. bajante p/ area AT (m, nom {:.4f} o int): ".format(d_nom_m)) or str(d_nom_m))
    r, r_str = pedir_r()
    r_aire = 1.0 - r
    ra_53 = r_aire ** (5.0 / 3.0)

    at_m2 = 0.25 * math.pi * d_baj_m * d_baj_m
    q_aire_m3 = vt * r_aire * at_m2
    q_aire_ls = q_aire_m3 * 1000.0
    d_ven_req = (q_aire_ls / (1.74 * ra_53)) ** (3.0 / 8.0)

    print("\n[Paso 4.1] Caudal de Aire y Diametro de Ventilacion (Pag. 12):")
    print("  r_aire = 1 - {} = {:.4f}, AT = pi*({:.4f})^2/4 = {:.6f} m2".format(
        r_str, r_aire, d_baj_m, at_m2))
    print("  Q_aire = Vt * r_aire * AT = {:.2f} * {:.4f} * {:.6f}".format(vt, r_aire, at_m2))
    print("  => Q_aire = {:.5f} m3/s = {:.2f} L/s".format(q_aire_m3, q_aire_ls))
    print("  D_vent_req = [ Q_aire / (1.74 * r_aire^(5/3)) ]^(3/8)")
    print("  D_vent_req = [ {:.2f} / (1.74 * {:.5f}) ]^(3/8) = {:.3f} pulg".format(
        q_aire_ls, ra_53, d_ven_req))
    pausar()

    d_ven_nom = float(input("\nDiam. nominal ventilacion elegido D_ven (pulg) [3]: ") or "3")
    # Pag 13: 3" ventilacion liviana D_int = 78.99 mm (0.07899 m = 3.1098")
    d_v_def = "78.99" if abs(d_ven_nom - 3.0) < 0.01 else "{:.2f}".format(d_ven_nom * 25.4)
    d_ven_mm = float(input("Diam. interno D_ven (mm, 3\"=78.99 o nom) [{}]: ".format(d_v_def)) or d_v_def)
    d_ven_m = d_ven_mm / 1000.0
    d_ven_in_real = d_ven_mm / 25.4

    visc = 1.6e-5
    nr_aire = (vt * d_ven_m) / visc
    ks_mm = 0.0015
    eps = ks_mm / d_ven_mm
    # Factor f por Swamee-Jain (Moody)
    f_moody = 0.25 / ((math.log10(eps / 3.7 + 5.74 / (nr_aire ** 0.9))) ** 2) if nr_aire > 0 else 0.029

    print("\n[Paso 4.2] Reynolds, Moody y Longitud Equivalente Le (Pag. 13):")
    print("  NR_aire = Vt * D_vent / visc = {:.2f} * {:.5f} / 1.6e-5 = {:.2f}".format(
        vt, d_ven_m, nr_aire))
    print("  Rugosidad rel. eps = ks/D = 0.0015/{:.2f} = {:.2e} -> f_Moody ~ {:.3f}".format(
        d_ven_mm, eps, f_moody))
    f_aire = float(input("Factor de friccion f a usar (ej. 0.029 o 0.026) [0.029]: ") or "0.029")

    le_nom = 2.66 * (d_ven_nom ** 5) / (f_aire * (q_aire_ls ** 2))
    le_int = 2.66 * (d_ven_in_real ** 5) / (f_aire * (q_aire_ls ** 2))
    le_310 = 2.66 * (round(d_ven_in_real, 1) ** 5) / (f_aire * (round(q_aire_ls, 1) ** 2))

    print("  Formula: Le = 2.66 * D_ven^5 / (f * Q_aire^2)")
    print("  - Con D_int = {:.2f}\" (Pag. 13): Le = {:.1f} m".format(round(d_ven_in_real, 1), le_310))
    print("  - Con D_int exacto ({:.3f}\")   : Le = {:.1f} m".format(d_ven_in_real, le_int))
    print("  - Con D_nominal ({:.1f}\")       : Le = {:.1f} m".format(d_ven_nom, le_nom))
    pausar()

def bajante_lluvias():
    print("\n=== BAJANTE DE AGUAS LLUVIAS (PAG. 19-20 Y PARCIAL 1.4) ===")
    print("1: Hallar Area Maxima de Drenaje A_max (dado D_bar en pulg)")
    print("2: Hallar Diametro de Bajante D_BALL (dada Area A, i, C - Pag. 19-20)")
    modo = input("Modo (1/2) [1]: ") or "1"

    print("\nUnidades de la Intensidad de lluvia (I):")
    print("  1: mm/hr (ej. 120 o 149.1 mm/hr) | 2: pulg/hr (ej. 5.87 pulg/hr)")
    u_i = input("Seleccione (1/2) [1]: ") or "1"
    i_val = float(input("Intensidad de lluvia I: "))
    c_esc = float(input("Coeficiente de escorrentia C (ej. 0.90 o 0.95) [0.90]: ") or "0.90")
    r, r_str = pedir_r()
    r_53 = r ** (5.0 / 3.0)

    i_mm_hr = i_val * 25.4 if u_i == "2" else i_val
    i_ls_m2 = i_mm_hr / 3600.0

    if modo == "1":
        d_in = float(input("Diametro de bajante D_bar (pulg, ej. 3): "))
        d_83 = d_in ** (8.0 / 3.0)
        q_bar = 1.737 * r_53 * d_83
        ci = c_esc * i_ls_m2
        a_max = q_bar / ci
        print("\n[Paso 1] Capacidad Q_bar = 1.737 * r^(5/3) * D^(8/3) = {:.3f} L/s".format(q_bar))
        if abs(d_in - 3.0) < 0.01 and abs(r - 7.0 / 24.0) < 0.01:
            print("  (Nota parcial redondeado: Q_bar = 4.142 L/s)")
        print("[Paso 2] Intensidad i = {:.3f}/3600 = {:.6f} L/(s*m2)".format(i_mm_hr, i_ls_m2))
        print("[Paso 3] A_max = Q_bar / (C*i) = {:.2f} m2".format(a_max))
        if abs(d_in - 3.0) < 0.01 and abs(r - 7.0 / 24.0) < 0.01:
            print("  (Con Q_bar=4.142 L/s: A_max = {:.2f} m2)".format(4.142 / round(ci, 6)))
    else:
        area = float(input("Area de cubierta/drenaje A (m2, ej. 50): "))
        q_lluv = c_esc * i_ls_m2 * area
        d_req_174 = (q_lluv / (1.74 * r_53)) ** (3.0 / 8.0)
        d_req_1737 = (q_lluv / (1.737 * r_53)) ** (3.0 / 8.0)
        print("\n[Paso 1] Caudal Metodo Racional (Pag. 19):")
        print("  i = {:.2f} mm/hr / 3600 = {:.6f} L/(s*m2)".format(i_mm_hr, i_ls_m2))
        print("  Q_ALL = C * i * A = {:.2f} * {:.6f} * {:.2f} = {:.2f} L/s".format(
            c_esc, i_ls_m2, area, q_lluv))
        print("\n[Paso 2] Diametro requerido D_BALL (Pag. 20):")
        print("  D_BALL = [ Q_ALL / (1.74 * r^(5/3)) ]^(3/8)")
        print("  => D_BALL (con 1.74)  = {:.2f} pulg".format(d_req_174))
        print("  => D_BALL (con 1.737) = {:.2f} pulg".format(d_req_1737))
    pausar()

def menu():
    while True:
        print("\n==============================")
        print(" BAJANTES, VENTILACION Y LLUV ")
        print("==============================")
        print("1. Paso 3: Bajante Sanitaria")
        print("2. Paso 4: Ventilacion (Moody)")
        print("3. Bajante Lluvias (A_max / D)")
        print("0. Salir")
        op = input("Opcion: ")
        if op == "1":
            diseno_bajante()
        elif op == "2":
            ventilacion_aire()
        elif op == "3":
            bajante_lluvias()
        elif op == "0":
            break

menu()

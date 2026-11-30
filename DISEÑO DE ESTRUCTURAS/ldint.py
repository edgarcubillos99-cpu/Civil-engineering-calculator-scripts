import math

def pausar():
    input("\n[EXE] para continuar...")

def pedir_unidades():
    print("\n1: SI (MPa, mm, m, kN) | 2: US (psi, in, ft, kips)")
    u = input("Unidades (1/2) [1]: ")
    return 2 if u == "2" else 1

def corte_barras_viga():
    print("\n=== 1. CORTE DE BARRAS Y ESTRIBOS BINDER ===")
    u = pedir_unidades()
    ln = float(input("Luz libre L (m o ft): "))
    wu = float(input("Carga uniforme wu (kN/m o kips/ft): "))
    bw = float(input("Ancho bw (mm o in): "))
    d = float(input("Altura efectiva d (mm o in): "))
    fc = float(input("f'c (MPa o psi): "))
    fy = float(input("fy long/estribos (MPa o psi): "))
    db = float(input("Diametro barra db (mm o in): "))
    ab = float(input("Area de 1 barra Ab (mm2 o in2): "))
    n_tot = int(input("Num total de barras en centro luz: "))
    n_cort = int(input("Num de barras a cortar: "))
    ld = float(input("Longitud desarrollo ld de la barra (mm o in): "))

    ul = "m" if u == 1 else "ft"
    us = "mm" if u == 1 else "in"
    um = "kN.m" if u == 1 else "ft-kips"

    n_cont = n_tot - n_cort
    as_tot = n_tot * ab
    as_cont = n_cont * ab

    f_m = 1e6 if u == 1 else 12000.0
    a_tot = as_tot * fy / (0.85 * fc * bw)
    pmn_tot = 0.90 * as_tot * fy * (d - 0.5 * a_tot) / f_m
    a_cont = as_cont * fy / (0.85 * fc * bw)
    pmn_cont = 0.90 * as_cont * fy * (d - 0.5 * a_cont) / f_m
    mu_max = wu * ln * ln / 8.0

    print("\n[Paso 1] Capacidades a flexion (phi=0.90):")
    print("  Mu_max = wu*L^2/8 = {:.2f}*{:.2f}^2/8 = {:.2f} {}".format(wu, ln, mu_max, um))
    print("  Con {} barras (As={:.1f}): a={:.2f} -> phi*Mn_tot = {:.2f} {}".format(
        n_tot, as_tot, a_tot, pmn_tot, um))
    print("  Con {} barras (As={:.1f}): a={:.2f} -> phi*Mn_cont = {:.2f} {}".format(
        n_cont, as_cont, a_cont, pmn_cont, um))

    disc = max(0.0, 1.0 - (8.0 * pmn_cont) / (wu * ln * ln))
    x_teo = 0.5 * ln * (1.0 - math.sqrt(disc))
    ext_m = max(d, 12.0 * db) / (1000.0 if u == 1 else 12.0)
    x_real = max(0.0, x_teo - ext_m)
    l_disp = 0.5 * ln - x_real
    ld_m = ld / (1000.0 if u == 1 else 12.0)

    print("\n[Paso 2] Punto teorico y real de corte desde el apoyo:")
    print("  Igualando Mu(x) = wu*L*x/2 - wu*x^2/2 = {:.2f}:".format(pmn_cont))
    print("  x_teo  = (L/2)*[1 - sqrt(1 - 8*pMn_cont/(wu*L^2))] = {:.3f} {}".format(x_teo, ul))
    print("  Ext    = max(d, 12*db) = {:.3f} {}".format(ext_m, ul))
    print("  x_real = x_teo - Ext = {:.3f} - {:.3f} = {:.3f} {}".format(
        x_teo, ext_m, x_real, ul))
    print("  Chequeo ld: L_disp(centro a corte) = {:.3f} vs ld = {:.3f} {}".format(
        l_disp, ld_m, ul))
    pausar()

    beta_b = float(n_cort) / float(n_tot)
    s_b_max = d / (8.0 * beta_b)
    l_zona = 0.75 * d
    c_b = 0.41 if u == 1 else 60.0
    av_b_req = c_b * bw * s_b_max / fy
    print("\n[Paso 3] Estribos adicionales en corte en traccion (ACI 9.7.3.5):")
    print("  beta_b = As_cort / As_tot = {}/{} = {:.3f}".format(n_cort, n_tot, beta_b))
    print("  Longitud de zona antes del corte = 0.75*d = {:.1f} {}".format(l_zona, us))
    print("  s_max_binder = d / (8*beta_b) = {:.1f} / (8*{:.3f}) = {:.1f} {}".format(
        d, beta_b, s_b_max, us))
    print("  Av_adic_min = {}*bw*s / fyt = {:.2f} ({}2)".format(c_b, av_b_req, us))
    pausar()

def chequeo_inflex_apoyo():
    print("\n=== 2. CHEQUEO EN APOYO SIMPLE / INFLEXION (PI) ===")
    u = pedir_unidades()
    mn = float(input("Momento nominal Mn (o phi*Mn/0.9) (kN.m o ft-kips): "))
    vu = float(input("Cortante mayorado Vu en punto (kN o kips): "))
    la = float(input("Long. embebida/efectiva la (mm o in): "))
    ld = float(input("Long. desarrollo requerida ld (mm o in): "))
    conf = input("Reaccion comprime extremos barra? (s/n) [s]: ")

    us = "mm" if u == 1 else "in"
    fac = 1.3 if conf.lower() == "s" else 1.0
    f_c = 1000.0 if u == 1 else 12.0
    mn_vu = (mn / vu) * f_c
    lim_ld = fac * mn_vu + la

    print("\n[Paso 1] Condicion normativa: ld <= {:.1f}*(Mn/Vu) + la".format(fac))
    print("  Mn / Vu = ({:.2f} / {:.2f}) * {:.0f} = {:.1f} {}".format(
        mn, vu, f_c, mn_vu, us))
    print("  Limite  = {:.1f}*{:.1f} + {:.1f} = {:.1f} {}".format(
        fac, mn_vu, la, lim_ld, us))
    print("\n[Paso 2] Comparar con ld = {:.1f} {}:".format(ld, us))
    print("  -> {}".format("CUMPLE (ld <= limite)" if ld <= lim_ld else
                           "NO CUMPLE! Usar barras de menor diametro."))
    pausar()

def voladizo_columna():
    print("\n=== 3. VIGA EN VOLADIZO + ANCLAJE EN COLUMNA ===")
    u = pedir_unidades()
    l_vol = float(input("Longitud voladizo L (mm o in): "))
    bw = float(input("Ancho viga bw (mm o in): "))
    d = float(input("Altura efectiva viga d (mm o in): "))
    h_col = float(input("Espesor columna h_col (mm o in): "))
    rec_c = float(input("Recubrimiento libre en columna (mm o in): "))
    db = float(input("Diametro barra sup db (mm o in): "))
    fy = float(input("fy (MPa o psi): "))
    fc = float(input("f'c (MPa o psi): "))
    cc = float(input("cb gobernante en viga (mm o in): "))
    atr = float(input("Area estribo viga Atr (mm2 o in2): "))
    s_tr = float(input("Espaciamiento estribos s en viga (mm o in): "))
    n_b = float(input("Num barras sup n: "))
    as_r = float(input("Factor (As_req / As_prov) en cara [1.0]: ") or "1.0")

    us = "mm" if u == 1 else "in"
    rt = min(math.sqrt(fc), 8.3 if u == 1 else 100.0)
    lim_db = 19.5 if u == 1 else 0.76
    psi_t = 1.3
    psi_s = 0.8 if db <= lim_db else 1.0
    ktr = (40.0 * atr) / (s_tr * n_b) if s_tr > 0 else 0.0
    conf_v = min(2.5, (cc + ktr) / db)
    c_gen = 1.1 if u == 1 else 40.0 / 3.0

    ld_viga = (fy / (c_gen * rt)) * (psi_t * psi_s / conf_v) * db * as_r
    conf_c = min(2.5, cc / db)
    ld_col = (fy / (c_gen * rt)) * (psi_t * psi_s / conf_c) * db * as_r

    c_h = 0.24 if u == 1 else 0.02
    ldh_b = (c_h * fy / rt) * db
    ldh_col = ldh_b * 0.7 * as_r
    disp_col = h_col - rec_c

    print("\n[Paso 1] Desarrollo en el voladizo (con estribos de viga):")
    print("  Ktr = 40*{:.2f}/({:.1f}*{:.0f}) = {:.2f} -> (cb+Ktr)/db = {:.2f}".format(
        atr, s_tr, n_b, ktr, conf_v))
    print("  ld_viga = {:.1f} {} vs L_vol = {:.1f} {} -> {}".format(
        ld_viga, us, l_vol, us, "CUMPLE" if ld_viga <= l_vol else "NO CUMPLE"))

    print("\n[Paso 2] Desarrollo como barra recta dentro de la columna:")
    print("  Sin Ktr de viga: cb/db = {:.2f} -> ld_col = {:.1f} {}".format(conf_c, ld_col, us))
    print("  Espacio disp = h_col - recub = {:.1f} {} -> {}".format(
        disp_col, us, "CUMPLE" if ld_col <= disp_col else "NO CUMPLE"))

    print("\n[Paso 3] Con gancho estandar de 90 deg en la columna:")
    print("  ldh_base = {:.1f} -> Con 0.7*(As_r/As_p): ldh = {:.1f} {}".format(
        ldh_b, ldh_col, us))
    print("  Comparar {:.1f} vs disp {:.1f} {} -> {}".format(
        ldh_col, disp_col, us, "CUMPLE GANCHO" if ldh_col <= disp_col else "NO CUMPLE"))
    pausar()

def viga_continua_ld():
    print("\n=== 4. DETALLADO VIGA CONTINUA (Segura Prob 4.1) ===")
    u = pedir_unidades()
    ln = float(input("Luz libre del vano ln (m o ft): "))
    d = float(input("Altura efectiva d (mm o in): "))
    db_neg = float(input("Diametro barra negativa db_neg (mm o in): "))
    db_pos = float(input("Diametro barra positiva db_pos (mm o in): "))
    x_pi_neg = float(input("Dist. de cara apoyo a PI negativo (m o ft): "))
    x_pi_pos = float(input("Dist. de cara apoyo a PI positivo (m o ft): "))
    ld_neg = float(input("ld calculada barra negativa (mm o in): "))
    ld_pos = float(input("ld calculada barra positiva (mm o in): "))

    us = "mm" if u == 1 else "in"
    f_l = 1000.0 if u == 1 else 12.0
    ln_u = ln * f_l
    pi_n_u = x_pi_neg * f_l
    pi_p_u = x_pi_pos * f_l

    ext_neg = max(d, 12.0 * db_neg, ln_u / 16.0)
    l_neg_cara = max(ld_neg, pi_n_u + ext_neg)
    ext_pos = max(d, 12.0 * db_pos)
    pen_min = 150.0 if u == 1 else 6.0
    l_disp_pos = (0.5 * ln_u) - pi_p_u

    print("\n[Paso 1] Bastones negativos (superiores):")
    print("  Ext tras PI_neg = max(d={:.0f}, 12db={:.0f}, ln/16={:.0f}) = {:.0f} {}".format(
        d, 12.0 * db_neg, ln_u / 16.0, ext_neg, us))
    print("  Long. desde cara = max(ld={:.0f}, PI+Ext={:.0f}) = {:.0f} {}".format(
        ld_neg, pi_n_u + ext_neg, l_neg_cara, us))
    print("\n[Paso 2] Barras positivas (inferiores):")
    print("  Cortadas: pasar PI_pos en max(d, 12db) = {:.0f} {}".format(ext_pos, us))
    print("  Continuas (>=1/3 As_pos): penetrar al apoyo >= {:.0f} {}".format(pen_min, us))
    print("  Long. disp centro a PI_pos = {:.0f} vs ld_pos = {:.0f} {}".format(
        l_disp_pos, ld_pos, us))
    pausar()

def menu():
    while True:
        print("\n==============================")
        print(" LONG. DESARROLLO INTERM (ld) ")
        print("==============================")
        print("1. Corte barras + Estribos")
        print("2. Chequeo PI/Apoyo (Mn/Vu+la)")
        print("3. Voladizo + Anclaje Columna")
        print("4. Detallado Viga Continua")
        print("0. Salir")
        op = input("Opcion: ")
        if op == "1":
            corte_barras_viga()
        elif op == "2":
            chequeo_inflex_apoyo()
        elif op == "3":
            voladizo_columna()
        elif op == "4":
            viga_continua_ld()
        elif op == "0":
            break

menu()

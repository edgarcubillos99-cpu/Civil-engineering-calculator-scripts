import math

def pausar():
    input("\n[EXE] para continuar...")

def tramo_agua_pot():
    print("\n=== 1. CALCULO DE TRAMO DE AGUA POTABLE ===")
    q_ls = float(input("Caudal de diseno Q (L/s): "))
    d_mm = float(input("Diametro interno D (mm): "))
    l_m = float(input("Longitud del tramo L (m): "))
    print("Metodo de perdida por friccion (hf):")
    print("  1: Hazen-Williams (D >= 2\"): hf = 10.67*L*Q^1.852/(C^1.852*D^4.87)")
    print("     (o ec. profesor: 10.48*L*Q^1.852/(C^1.852*D^4.87))")
    print("  2: Flamant (D < 2\"): hf = 1295.28*Cf*Q^1.75*L / D^4.75 (o SI)")
    print("  3: Darcy-Weisbach: hf = f*(L/D)*(V^2/(2g))")
    m_hf = input("Seleccione (1/2/3) [1]: ") or "1"

    q_m3 = q_ls / 1000.0
    d_m = d_mm / 1000.0
    area = 0.25 * math.pi * d_m * d_m
    vel = q_m3 / area
    hv = (vel * vel) / (2.0 * 9.81)

    print("\n[Paso 1] Continuidad y chequeo de velocidad:")
    print("  A = pi*D^2/4 = pi*({:.4f})^2/4 = {:.6f} m2".format(d_m, area))
    print("  V = Q / A = {:.6f} / {:.6f} = {:.3f} m/s".format(q_m3, area, vel))
    print("  Cabeza de velocidad V^2/(2g) = {:.4f} m.c.a.".format(hv))
    if vel < 0.60:
        print("  ALERTA: V < V_min (0.60 m/s -> riesgo de sedimentacion).")
    elif vel > 2.50:
        print("  ALERTA: V > V_max (2.50 m/s -> erosion, ruido y golpe ariete).")
    else:
        print("  ESTADO V: CUMPLE (0.60 <= V <= 2.50 m/s).")

    if m_hf == "1":
        c_hw = float(input("Coeficiente Hazen-Williams C (PVC=150) [150]: ") or "150")
        k_hw = float(input("Constante ec. (10.48 prof o 10.67 SI) [10.48]: ") or "10.48")
        hf = k_hw * l_m * (q_m3 ** 1.852) / ((c_hw ** 1.852) * (d_m ** 4.87))
        print("\n[Paso 2] Perdida por friccion (Hazen-Williams):")
        print("  hf = {:.2f} * L * Q^1.852 / (C^1.852 * D^4.87)".format(k_hw))
        print("  hf = {:.4f} m.c.a. (J = hf/L = {:.4f} m/m)".format(hf, hf / l_m if l_m > 0 else 0))
    elif m_hf == "2":
        cf = float(input("Coeficiente Flamant Cf (PVC=0.000135 o 0.00054) [0.000135]: ") or "0.000135")
        # Mostrar ambas variantes (formula profesor con Q en L/s, D en mm vs SI m3/s, m)
        hf_prof = 1295.28 * cf * ((q_ls ** 1.75) / (d_mm ** 4.75)) * l_m
        hf_si = 4.0 * cf * ((q_m3 ** 1.75) / (d_m ** 4.75)) * l_m
        print("\n[Paso 2] Perdida por friccion (Flamant):")
        print("  Ec. Profesor (1295.28*Cf*Q_Ls^1.75/D_mm^4.75*L) = {:.4f} m".format(hf_prof))
        print("  Ec. Flamant SI (6.102*Cf*Q_m3^1.75/D_m^4.75*L)  = {:.4f} m".format(
            6.102 * cf * ((q_m3 ** 1.75) / (d_m ** 4.75)) * l_m))
        hf = float(input("Usar hf (m.c.a.) [{:.4f}]: ".format(hf_prof)) or str(hf_prof))
    else:
        f_dw = float(input("Factor de friccion Darcy f [0.020]: ") or "0.020")
        hf = f_dw * (l_m / d_m) * hv
        print("\n[Paso 2] Perdida por friccion (Darcy-Weisbach):")
        print("  hf = f*(L/D)*(V^2/2g) = {:.4f}*({:.2f}/{:.4f})*{:.4f} = {:.4f} m.c.a.".format(
            f_dw, l_m, d_m, hv, hf))

    sum_k = float(input("\nSuma de coef. de accesorios Sum(K) [0]: ") or "0")
    hl_1 = 0.0826 * sum_k * (q_m3 ** 2) / (d_m ** 4)
    hl_2 = sum_k * hv
    print("\n[Paso 3] Perdidas menores por accesorios (hl):")
    print("  hl = Sum(K) * V^2/(2g) = {:.2f} * {:.4f} = {:.4f} m.c.a.".format(sum_k, hv, hl_2))
    print("  Perdida total h_tot = hf + hl = {:.4f} + {:.4f} = {:.4f} m.c.a.".format(
        hf, hl_2, hf + hl_2))
    pausar()

    if (input("\nAplicar Ecuacion de Bernoulli entre 1 y 2? (s/n) [s]: ") or "s").lower() == "s":
        z1 = float(input("Cota inicial Z1 (m) [0]: ") or "0")
        p1 = float(input("Presion inicial P1/gamma (m.c.a.): "))
        z2 = float(input("Cota final Z2 (m) [0]: ") or "0")
        hb = float(input("Cabeza de bomba H_bomba (m.c.a.) [0]: ") or "0")
        p2 = z1 + p1 - z2 - hf - hl_2 + hb
        p2_psi = p2 * 1.4223
        print("\n[Paso 4] Ecuacion de Energia (Bernoulli):")
        print("  P2/g = Z1 + P1/g - Z2 - hf - hl + H_bomba")
        print("  P2/g = {:.2f} + {:.2f} - {:.2f} - {:.4f} - {:.4f} + {:.2f}".format(
            z1, p1, z2, hf, hl_2, hb))
        print("  => P2/gamma = {:.3f} m.c.a. ({:.2f} PSI)".format(p2, p2_psi))
        print("  Chequeo normativo: P_min=10.5 mca(15 PSI), ducha=15.5-17.6 mca(22-25 PSI),")
        print("                     P_max=50.0 mca(71 PSI).")
        if p2 > 50.0:
            print("  ALERTA: P2 > 50 m.c.a. (71 PSI)! Requiere Valvula Reguladora (VRP).")
        elif p2 < 10.5:
            print("  ALERTA: P2 < 10.5 m.c.a. (15 PSI)! Presion insuficiente.")
        else:
            print("  ESTADO PRESION: CUMPLE RANGO ADMISIBLE.")
        pausar()

def teoria_parcial():
    while True:
        print("\n=== 2. GUIA TEORICA Y PASO A PASO DEL PARCIAL ===")
        print("1. (1.1) Ecuaciones y Parametros Minimos Agua Potable")
        print("2. (1.2) Cuando instalar Valvulas Reguladoras (VRP)")
        print("3. (1.3) Relaciones rw, r_aire y Long. Terminal en Bajantes")
        print("4. Resumen Pasos 1 a 5: Red Sanitaria y Ventilacion")
        print("0. Volver")
        s = input("Seleccione (1-4/0): ")
        if s == "1":
            print("\n--- 1.1 ECUACIONES AGUA POTABLE ---")
            print("1) Continuidad: Q = V * A [m3/s]")
            print("2) Caudal diseno (Hunter/NTC 1500): Q = f(UD) [L/s]")
            print("3) Perdida por friccion (hf):")
            print("   - Hazen-Williams (D>=2\"): hf = 10.48*L*Q^1.852/(C^1.852*D^4.87)")
            print("   - Flamant (D<2\"): hf = 1295.28 * Cf * (Q^1.75 / D^4.75) * L")
            print("   - Darcy-Weisbach: hf = f * (L/D) * (V^2 / (2g))")
            print("4) Perdidas menores (hl): hl = 7.89e-4*Sum(K)*Q^2/D^4 = Sum(K)*V^2/2g")
            print("5) Bernoulli: Z1+P1/g+V1^2/2g - hf - hl + H_b = Z2+P2/g+V2^2/2g")
            pausar()
            print("\n--- 1.1 PARAMETROS MINIMOS Y JUSTIFICACION ---")
            print("- V_min = 0.60 m/s: Evita sedimentacion y acumulacion de aire/bacterias.")
            print("- V_max = 2.0 a 2.50 m/s: Previene erosion en PVC, ruido y golpe ariete.")
            print("- P_min en aparato critico: 15 PSI (10.5 m.c.a.) en lavamanos;")
            print("  22 a 25 PSI en calentadores/duchas (garantiza encendido y llenado).")
            print("- P_max admisible = 50 m.c.a. (71 PSI): Evita falla de empaquetaduras")
            print("  y rotura de aparatos sanitarios.")
            pausar()
        elif s == "2":
            print("\n--- 1.2 VALVULAS REGULADORAS DE PRESION (VRP) ---")
            print("Se deben instalar en 3 situaciones:")
            print("1) Exceso de Presion Estatica/Dinamica: Cuando la presion de servicio")
            print("   supera el limite maximo normativo de 50 m.c.a. (71 PSI).")
            print("2) Edificios de Gran Altura (Zonificacion): En torres > 12-15 pisos")
            print("   (gravedad o hidroneumatico), la columna estatica dZ genera")
            print("   sobrepresion en pisos bajos. Se ponen VRP para estabilizar")
            print("   entre 15 y 35 PSI (10-25 m.c.a.).")
            print("3) Proteccion de Griferias y Medidores: Evita ruidos, cavitacion")
            print("   en valvulas y desgaste de sellos en instalaciones domiciliarias.")
            pausar()
        elif s == "3":
            print("\n--- 1.3 RELACIONES (rw, r_aire) Y LONG. TERMINAL (LT) ---")
            print("El agua desciende formando una corona circular pegada a la pared,")
            print("dejando un nucleo central de aire:")
            print("1) Relacion de Area de Agua (rw o r):")
            print("   rw = Ac / AT = 7/24 = 0.2917 (~29% del area es agua).")
            print("2) Relacion de Area de Aire (r_aire):")
            print("   r_aire = 1 - rw = 17/24 = 0.7083 (~71% del area es aire libre).")
            print("3) Velocidad Terminal (Vt) y Longitud Terminal (LT):")
            print("   Vt = 2.76 * (Q_bar / D_bar_pulg)^(2/5) [m/s]")
            print("   LT = 0.10 * (Vt)^2 [m]  o  LT = 10 * D_bar [m].")
            pausar()
        elif s == "4":
            print("\n--- RESUMEN PASOS 1 A 5 (RED SANITARIA) ---")
            print("Paso 1 (Caudal): Q = 0.1163*(UD)^0.6875 o Qd = Sum(q)*Fs*K2")
            print("        con Fs = 1/sqrt(n-1).")
            print("Paso 2 (Ramales): D_teo = 1.55*(Q*n/So^0.5)^(3/8) [m], n=0.009.")
            print("        Si hay WC -> D >= 4\" (107mm). Ocupacion yw/D <= 0.75.")
            print("        Fuerza tractiva: tau_o = 1000*RHr*So >= 0.15 kgf/m2.")
            print("Paso 3 (Bajantes): Q_bar = 1.737 * r^(5/3) * D_bar^(8/3) [L/s].")
            print("Paso 4 (Ventilacion): Q_aire = Vt * r_aire * AT.")
            print("        Le_max = 2.66 * D_ven^5 / (f * Q_aire^2) [m], f=0.026.")
            print("Paso 5 (Cajas): CB = CC - D; h = CR - CB (<=1.5m Caja, >1.5m Pozo).")
            pausar()
        elif s == "0":
            break

def menu():
    while True:
        print("\n==============================")
        print(" AGUA POTABLE Y TEORIA PARCIAL")
        print("==============================")
        print("1. Calcular Tramo Agua Potable")
        print("2. Guia Teorica Parcial (1.1-4)")
        print("0. Salir")
        op = input("Opcion: ")
        if op == "1":
            tramo_agua_pot()
        elif op == "2":
            teoria_parcial()
        elif op == "0":
            break

menu()

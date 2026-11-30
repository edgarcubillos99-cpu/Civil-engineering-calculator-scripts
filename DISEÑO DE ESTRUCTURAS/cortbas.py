import math

def pausar():
    input("\n[EXE] para continuar...")

def pedir_unidades():
    print("\n1: SI (MPa, mm, m, kN) | 2: US (psi, in, ft, kips)")
    u = input("Unidades (1/2) [1]: ")
    return 2 if u == "2" else 1

def factores_cortante(u, fc, lam):
    rt = math.sqrt(fc)
    if u == 1:
        return 0.17 * lam * rt, 0.66 * rt, 0.33 * rt, 0.062 * rt, 0.35, 1000.0, "0.17"
    return 2.0 * lam * rt, 8.0 * rt, 4.0 * rt, 0.75 * rt, 50.0, 1000.0, "2.0"

def cap_seccion():
    print("\n=== 1. CAPACIDAD A CORTANTE (phi*Vn) ===")
    u = pedir_unidades()
    bw = float(input("Ancho bw (mm o in): "))
    d = float(input("Altura efectiva d (mm o in): "))
    fc = float(input("f'c (MPa o psi): "))
    fyt = float(input("fyt estribos (MPa o psi): "))
    lam = float(input("Factor liviano lambda [1.0]: ") or "1.0")
    phi = float(input("Factor phi [0.75]: ") or "0.75")
    av = float(input("Area estribo Av (mm2 o in2, 0=sin): "))
    s = float(input("Espaciamiento s (mm o in, 0 si Av=0): ") or "0")

    vc_c, vs_m, vs_l, av_c1, av_c2, ff, c_str = factores_cortante(u, fc, lam)
    uf = "kN" if u == 1 else "kips"
    ul = "mm" if u == 1 else "in"
    ua = "mm2" if u == 1 else "in2"

    vc = vc_c * bw * d / ff
    phi_vc = phi * vc
    vs_max = vs_m * bw * d / ff
    vs_lim = vs_l * bw * d / ff

    print("\n[Paso 1] Resistencia del concreto (Vc):")
    print("  Vc = {}*lam*sqrt(f'c)*bw*d / 1000".format(c_str))
    print("  Vc = {}*{:.2f}*sqrt({:.1f})*{:.1f}*{:.1f}/1000".format(c_str, lam, fc, bw, d))
    print("  Vc = {:.2f} {} -> phi*Vc = {:.2f}*{:.2f} = {:.2f} {}".format(
        vc, uf, phi, vc, phi_vc, uf))
    print("  Umbral 0.5*phi*Vc = {:.2f} {}".format(0.5 * phi_vc, uf))

    if av <= 0 or s <= 0:
        print("\n[Paso 2] Sin refuerzo transversal (Av=0):")
        print("  Vu_max admisible = 0.5*phi*Vc = {:.2f} {}".format(0.5 * phi_vc, uf))
        pausar()
        return

    vs = av * fyt * d / (s * ff)
    print("\n[Paso 2] Resistencia de los estribos (Vs):")
    print("  Vs = Av*fyt*d / (s*1000)")
    print("  Vs = {:.2f}*{:.0f}*{:.1f} / ({:.1f}*1000) = {:.2f} {}".format(
        av, fyt, d, s, vs, uf))
    print("  Chequeo seccion: Vs_max = {:.2f} {}".format(vs_max, uf))
    if vs > vs_max:
        print("  ALERTA: Vs > Vs_max! Falla por aplastamiento del alma.")
    vs_ef = min(vs, vs_max)
    pausar()

    s_max1 = min(d / 2.0, 600.0 if u == 1 else 24.0)
    s_max2 = min(d / 4.0, 300.0 if u == 1 else 12.0)
    s_max_av = min(av * fyt / (av_c1 * bw), av * fyt / (av_c2 * bw))
    s_geo = s_max2 if vs > vs_lim else s_max1
    s_max = min(s_geo, s_max_av)
    av_min = max(av_c1 * bw * s / fyt, av_c2 * bw * s / fyt)

    print("\n[Paso 3] Chequeo de Av_min y espaciamiento s_max:")
    print("  Limite Vs para d/2 vs d/4 = {:.2f} {}".format(vs_lim, uf))
    print("  s_max_geom = {:.1f} {}, s_max(Av_min) = {:.1f} {}".format(
        s_geo, ul, s_max_av, ul))
    print("  s_max gobernante = {:.1f} {} (s prov = {:.1f})".format(s_max, ul, s))
    print("  Av_min (para s={:.1f}) = {:.2f} {} (Av prov = {:.2f})".format(
        s, av_min, ua, av))

    vn = vc + vs_ef
    phi_vn = phi * vn
    print("\n[Paso 4] Capacidad total de diseno (phi*Vn):")
    print("  phi*Vn = phi*(Vc + Vs) = {:.2f}*({:.2f} + {:.2f})".format(phi, vc, vs_ef))
    print("  => phi*Vn = {:.2f} {}".format(phi_vn, uf))
    pausar()

def esp_estribos():
    print("\n=== 2. ESPACIAMIENTO DE ESTRIBOS (s) ===")
    u = pedir_unidades()
    vu = float(input("Cortante ultimo Vu (kN o kips): "))
    bw = float(input("Ancho bw (mm o in): "))
    d = float(input("Altura efectiva d (mm o in): "))
    fc = float(input("f'c (MPa o psi): "))
    fyt = float(input("fyt estribos (MPa o psi): "))
    av = float(input("Area estribo Av (2 ramas, mm2 o in2): "))
    lam = float(input("Factor lambda [1.0]: ") or "1.0")
    phi = float(input("Factor phi [0.75]: ") or "0.75")

    vc_c, vs_m, vs_l, av_c1, av_c2, ff, c_str = factores_cortante(u, fc, lam)
    uf = "kN" if u == 1 else "kips"
    ul = "mm" if u == 1 else "in"

    vc = vc_c * bw * d / ff
    phi_vc = phi * vc
    vs_max = vs_m * bw * d / ff
    vs_lim = vs_l * bw * d / ff

    print("\n[Paso 1] Aporte del concreto (phi*Vc):")
    print("  Vc = {}*lam*sqrt(f'c)*bw*d/1000 = {:.2f} {}".format(c_str, vc, uf))
    print("  phi*Vc = {:.2f}*{:.2f} = {:.2f} {}".format(phi, vc, phi_vc, uf))
    print("  0.5*phi*Vc = {:.2f} {}".format(0.5 * phi_vc, uf))

    s_av1 = av * fyt / (av_c1 * bw)
    s_av2 = av * fyt / (av_c2 * bw)
    s_av = min(s_av1, s_av2)
    s_g1 = min(d / 2.0, 600.0 if u == 1 else 24.0)
    s_g2 = min(d / 4.0, 300.0 if u == 1 else 12.0)

    if vu <= 0.5 * phi_vc:
        print("\n[Paso 2] Como Vu ({:.2f}) <= 0.5*phi*Vc ({:.2f}):".format(vu, 0.5 * phi_vc))
        print("  => NO requiere estribos por cortante.")
        pausar()
        return
    elif vu <= phi_vc:
        print("\n[Paso 2] Como 0.5*phi*Vc < Vu ({:.2f}) <= phi*Vc ({:.2f}):".format(vu, phi_vc))
        print("  Requiere refuerzo minimo Av_min:")
        print("  s_max(Av_min) = min({:.1f}, {:.1f}) = {:.1f} {}".format(s_av1, s_av2, s_av, ul))
        print("  s_max(geom)   = min(d/2, 600mm o 24in) = {:.1f} {}".format(s_g1, ul))
        print("  => USAR s <= {:.1f} {}".format(min(s_av, s_g1), ul))
        pausar()
        return

    phi_vs = vu - phi_vc
    vs_req = phi_vs / phi
    print("\n[Paso 2] Cortante que debe tomar el acero (Vs):")
    print("  phi*Vs = Vu - phi*Vc = {:.2f} - {:.2f} = {:.2f} {}".format(
        vu, phi_vc, phi_vs, uf))
    print("  Vs_req = phi*Vs / phi = {:.2f} / {:.2f} = {:.2f} {}".format(
        phi_vs, phi, vs_req, uf))
    print("  Vs_max admisible = {:.2f} {}".format(vs_max, uf))

    if vs_req > vs_max:
        print("  ERROR: Vs_req > Vs_max! Se debe aumentar bw o d.")
        pausar()
        return
    pausar()

    s_res = av * fyt * d / (vs_req * ff)
    s_geo = s_g2 if vs_req > vs_lim else s_g1
    s_dis = min(s_res, s_geo, s_av)

    print("\n[Paso 3] Espaciamiento por resistencia y limites s_max:")
    print("  1) Por resistencia: s = Av*fyt*d / (Vs_req*1000)")
    print("     s = {:.2f}*{:.0f}*{:.1f} / ({:.2f}*1000) = {:.1f} {}".format(
        av, fyt, d, vs_req, s_res, ul))
    print("  2) Por Av_min: s_max = Av*fyt/(c*bw) = {:.1f} {}".format(s_av, ul))
    print("  3) Por geometria ({}): s_max = {:.1f} {}".format(
        "Vs > 4sqrt(fc)->d/4" if vs_req > vs_lim else "Vs <= 4sqrt(fc)->d/2", s_geo, ul))
    print("  => ESPACIAMIENTO GOBERNANTE: s <= {:.1f} {}".format(s_dis, ul))
    pausar()

def carga_max_viga():
    print("\n=== 3. CARGA UNIFORME MAXIMA (wu) EN VIGA ===")
    u = pedir_unidades()
    ln = float(input("Luz libre ln (m o ft): "))
    bw = float(input("Ancho bw (mm o in): "))
    d = float(input("Altura efectiva d (mm o in): "))
    fc = float(input("f'c (MPa o psi): "))
    fyt = float(input("fyt estribos (MPa o psi): "))
    av = float(input("Area estribo Av (mm2 o in2, 0=sin): "))
    s = float(input("Espaciamiento s (mm o in, 0 si Av=0): ") or "0")
    lam = float(input("Factor lambda [1.0]: ") or "1.0")
    phi = float(input("Factor phi [0.75]: ") or "0.75")

    vc_c, vs_m, _, _, _, ff, _ = factores_cortante(u, fc, lam)
    vc = vc_c * bw * d / ff
    phi_vc = phi * vc
    d_m = d / 1000.0 if u == 1 else d / 12.0
    uw = "kN/m" if u == 1 else "kips/ft"
    uf = "kN" if u == 1 else "kips"
    ul = "m" if u == 1 else "ft"

    print("\n[Paso 1] Capacidad a cortante de la seccion:")
    if av <= 0 or s <= 0:
        vu_adm = 0.5 * phi_vc
        print("  Sin estribos: Vu_adm = 0.5*phi*Vc = {:.2f} {}".format(vu_adm, uf))
    else:
        vs = min(av * fyt * d / (s * ff), vs_m * bw * d / ff)
        vu_adm = phi * (vc + vs)
        print("  Vc = {:.2f}, Vs = {:.2f} {}".format(vc, vs, uf))
        print("  Vu_adm = phi*(Vc + Vs) = {:.2f} {}".format(vu_adm, uf))

    brazo = 0.5 * ln - d_m
    wu_d = vu_adm / brazo if brazo > 0 else 0
    wu_ap = 2.0 * vu_adm / ln
    print("\n[Paso 2] Despejar wu en seccion critica a 'd' ({:.3f} {}):".format(d_m, ul))
    print("  Vu(d) = wu*(ln/2 - d) = wu*({:.2f}/2 - {:.3f}) = wu*{:.3f}".format(
        ln, d_m, brazo))
    print("  wu_max(a d)   = {:.2f} / {:.3f} = {:.2f} {}".format(vu_adm, brazo, wu_d, uw))
    print("  wu_max(apoyo) = 2*Vu_adm / ln = {:.2f} {}".format(wu_ap, uw))
    pausar()

def dim_seccion():
    print("\n=== 4. DIMENSIONAMIENTO (bw y d=k*bw) ===")
    u = pedir_unidades()
    vu = float(input("Cortante de diseno Vu (kN o kips): "))
    k = float(input("Relacion d/bw [2.0]: ") or "2.0")
    fc = float(input("f'c (MPa o psi): "))
    lam = float(input("Factor lambda [1.0]: ") or "1.0")
    phi = float(input("Factor phi [0.75]: ") or "0.75")

    vc_c, _, _, _, _, ff, c_str = factores_cortante(u, fc, lam)
    ul = "mm" if u == 1 else "in"

    print("\n[Paso 1] Ecuacion general con d = {:.2f}*bw:".format(k))
    print("  phi*Vc = phi*{}*sqrt(f'c)*bw*(k*bw)/1000".format(c_str))
    print("  Igualando Vu = F * (phi*Vc) -> bw = sqrt(Vu*1000 / (F*phi*vc_c*k))")
    print("\n[Paso 2] Dimensiones para cada criterio:")
    casos = [
        ("a) Sin estribos (Vu=0.5*pVc, F=0.5)", 0.5),
        ("b) Con Av_min   (Vu=1.0*pVc, F=1.0)", 1.0),
        ("c) Con Vs=2*Vc  (Vu=3.0*pVc, F=3.0)", 3.0),
        ("d) Seccion min  (Vs=4*Vc,    F=5.0)", 5.0)
    ]
    for nom, fac in casos:
        b_req = math.sqrt((vu * ff) / (fac * phi * vc_c * k))
        print("  " + nom)
        print("     -> bw = {:.1f} {}, d = {:.1f} {}".format(b_req, ul, k * b_req, ul))
    pausar()

def menu():
    while True:
        print("\n==============================")
        print("   CORTANTE BASICO (NSR/ACI)  ")
        print("==============================")
        print("1. Capacidad de seccion phi*Vn")
        print("2. Espaciamiento estribos s")
        print("3. Carga uniforme maxima wu")
        print("4. Dimensionar seccion bw y d")
        print("0. Salir")
        op = input("Opcion: ")
        if op == "1":
            cap_seccion()
        elif op == "2":
            esp_estribos()
        elif op == "3":
            carga_max_viga()
        elif op == "4":
            dim_seccion()
        elif op == "0":
            break

menu()

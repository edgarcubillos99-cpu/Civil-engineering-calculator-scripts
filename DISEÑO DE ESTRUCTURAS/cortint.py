import math

def pausar():
    input("\n[EXE] para continuar...")

def pedir_unidades():
    print("\n1: SI (MPa, mm, m, kN) | 2: US (psi, in, ft, kips)")
    return 2 if input("Unidades (1/2) [1]: ") == "2" else 1

def viga_zonas_dobl():
    print("\n=== 1. VIGA: ZONAS DE ESTRIBOS Y BARRAS A 45 DEG ===")
    u = pedir_unidades()
    l_eje = float(input("Luz entre ejes L (m o ft): "))
    c_ap = float(input("Ancho de apoyo c (m o ft, 0 si L=ln): "))
    wu = float(input("Carga mayorada wu (kN/m o kips/ft): "))
    bw = float(input("bw (mm o in): "))
    d = float(input("d (mm o in): "))
    fc = float(input("f'c (MPa o psi): "))
    fyt = float(input("fy estribos/dobladas (MPa o psi): "))
    av = float(input("Area estribo Av (mm2 o in2): "))
    phi = float(input("phi [0.75]: ") or "0.75")

    rt = math.sqrt(fc)
    d_m = d / 1000.0 if u == 1 else d / 12.0
    vc_c = 0.17 * rt if u == 1 else 2.0 * rt
    av_c1 = 0.062 * rt if u == 1 else 0.75 * rt
    av_c2 = 0.35 if u == 1 else 50.0
    uf, ul, us = ("kN", "m", "mm") if u == 1 else ("kips", "ft", "in")

    ln = l_eje - c_ap
    vu_ap = wu * ln / 2.0
    vu_d = vu_ap - wu * d_m
    vc = vc_c * bw * d / 1000.0
    phi_vc = phi * vc
    phi_vs = max(0.0, vu_d - phi_vc)

    print("\n[Paso 1] Cortante en cara de apoyo y seccion critica a 'd':")
    print("  ln = L - c = {:.2f} - {:.2f} = {:.2f} {}".format(l_eje, c_ap, ln, ul))
    print("  Vu(cara) = wu*ln/2 = {:.2f}*{:.2f}/2 = {:.2f} {}".format(wu, ln, vu_ap, uf))
    print("  Vu(d) = Vu(cara) - wu*d = {:.2f} - {:.2f}*{:.3f} = {:.2f} {}".format(vu_ap, wu, d_m, vu_d, uf))
    print("\n[Paso 2] Resistencia del concreto y exceso phi*Vs:")
    print("  phi*Vc = {:.2f} {}, 0.5*phi*Vc = {:.2f} {}".format(phi_vc, uf, 0.5 * phi_vc, uf))
    print("  phi*Vs = Vu(d) - phi*Vc = {:.2f} - {:.2f} = {:.2f} {}".format(vu_d, phi_vc, phi_vs, uf))
    pausar()

    s_req_l = (vu_ap - phi_vc) / wu if vu_ap > phi_vc else 0.0
    s_tot_l = (vu_ap - 0.5 * phi_vc) / wu if vu_ap > 0.5 * phi_vc else 0.0
    s_d = av * fyt * d / ((phi_vs / phi) * 1000.0) if phi_vs > 0 else 9999.0
    s_av = min(av * fyt / (av_c1 * bw), av * fyt / (av_c2 * bw))
    s_max = min(d / 2.0, 600.0 if u == 1 else 24.0, s_av)

    print("\n[Paso 3] Espaciamiento de estribos y longitudes S y S_tot:")
    print("  s_req(a d) = phi*Av*fyt*d / (phi*Vs*1000) = {:.1f} {}".format(s_d, us))
    print("  s_max(Av_min y d/2) = {:.1f} {}".format(s_max, us))
    print("  Zona Vu > phi*Vc     : S = (Vu_ap - pVc)/wu = {:.2f} {}".format(s_req_l, ul))
    print("  Zona Vu > 0.5*phi*Vc : S_tot = (Vu_ap - 0.5pVc)/wu = {:.2f} {}".format(s_tot_l, ul))

    if phi_vs > 0:
        f_u = 1000.0 if u == 1 else 12.0
        avt_solo = 0.5 * (phi_vs * 1000.0) * (s_req_l * f_u) / (phi * math.sqrt(2.0) * fyt * d)
        print("\n[Paso 4] Opcion Barras Dobladas a 45 deg (Segura 3.1b/c):")
        print("  Avt = 0.5*phi*Vs*S / (phi*sqrt(2)*fy*d) = {:.1f} ({}2)".format(avt_solo, us))
        s_est = float(input("Probar s fijo de estribos (0=omitir): ") or "0")
        if s_est > 0:
            p_vse = phi * av * fyt * d / (s_est * 1000.0)
            p_vsd = max(0.0, phi_vs - p_vse)
            sd_l = d_m + (s_req_l - d_m) * (p_vsd / phi_vs)
            avt_c = 0.5 * (p_vsd * 1000.0) * (sd_l * f_u) / (phi * math.sqrt(2.0) * fyt * d)
            print("  phi*Vs_est = phi*Av*fy*d/s = {:.2f} {}".format(p_vse, uf))
            print("  phi*Vs_dobl = {:.2f} - {:.2f} = {:.2f} {}".format(phi_vs, p_vse, p_vsd, uf))
            print("  Zona Sd = {:.2f} {} -> Avt_comb = {:.1f} ({}2)".format(sd_l, ul, avt_c, us))
    pausar()

def vc_detallado_viga():
    print("\n=== 2. Vc DETALLADO A LO LARGO DE LA VIGA ===")
    u = pedir_unidades()
    ln = float(input("Luz libre L (m o ft): "))
    wu = float(input("Carga uniforme wu (kN/m o kips/ft): "))
    pu = float(input("Carga puntual central Pu (kN o kips) [0]: ") or "0")
    ml = float(input("Momento extremo izq ML (kN.m o ft-kips) [0]: ") or "0")
    mr = float(input("Momento extremo der MR (kN.m o ft-kips) [0]: ") or "0")
    bw = float(input("bw (mm o in): "))
    d = float(input("d (mm o in): "))
    as_l = float(input("Acero long As (mm2 o in2): "))
    fc = float(input("f'c (MPa o psi): "))
    phi = float(input("phi [0.75]: ") or "0.75")

    rho_w = as_l / (bw * d)
    rt = math.sqrt(fc)
    d_m = d / 1000.0 if u == 1 else d / 12.0
    ra = 0.5 * wu * ln + 0.5 * pu + (ml - mr) / ln
    print("\n[Paso 1] Cuantia rho_w y reaccion de apoyo Ra:")
    print("  rho_w = As/(bw*d) = {:.1f}/({:.1f}*{:.1f}) = {:.5f}".format(as_l, bw, d, rho_w))
    print("  Ra = wu*L/2 + Pu/2 + (ML-MR)/L = {:.2f}".format(ra))
    if u == 1:
        print("  Ec: Vc = [0.16*sqrt(f'c) + 17*rho_w*(Vu*d/Mu)]*bw*d <= 0.29*sqrt(f'c)*bw*d")
    else:
        print("  Ec: Vc = [1.9*sqrt(f'c) + 2500*rho_w*(Vu*d/Mu)]*bw*d <= 3.5*sqrt(f'c)*bw*d")
    paso = float(input("Paso de tabla dx (m o ft) [0.5]: ") or "0.5")
    pts, x = [0.0, d_m], paso
    while x <= 0.5 * ln + 1e-6:
        pts.append(x)
        x += paso

    print("\n[Paso 2] Evaluacion por secciones:")
    print("  x   |   Vu   |   Mu   | Vud/Mu | phi*Vc_det | phi*Vs")
    print("--------------------------------------------------------")
    for xi in pts:
        vu_x = abs(ra - wu * xi - (pu if xi > 0.5 * ln else 0.0))
        mu_x = abs(ra * xi - 0.5 * wu * xi * xi - ml)
        ratio = min(1.0, (vu_x * d_m) / mu_x) if mu_x > 1e-6 else 1.0
        if u == 1:
            vc_x = min(0.29 * rt, 0.16 * rt + 17.0 * rho_w * ratio) * bw * d / 1000.0
        else:
            vc_x = min(3.5 * rt, 1.9 * rt + 2500.0 * rho_w * ratio) * bw * d / 1000.0
        pvc = phi * vc_x
        print("{:5.2f} | {:6.2f} | {:6.2f} | {:6.3f} | {:10.2f} | {:6.2f}".format(
            xi, vu_x, mu_x, ratio, pvc, max(0.0, vu_x - pvc)))
    pausar()

def cortante_axial():
    print("\n=== 3. CORTANTE CON CARGA AXIAL Nu (COMP/TRAC) ===")
    u = pedir_unidades()
    bw = float(input("bw (mm o in): "))
    h = float(input("Altura total h (mm o in): "))
    d = float(input("d (mm o in): "))
    as_l = float(input("Area acero As (mm2 o in2): "))
    fc = float(input("f'c (MPa o psi): "))
    vu = float(input("Cortante Vu en seccion (kN o kips): "))
    mu = float(input("Momento Mu en seccion (kN.m o ft-kips): "))
    nu = float(input("Axial Nu (+compresion, -traccion, kN o kips): "))
    phi = float(input("phi [0.75]: ") or "0.75")

    ag, rho_w, rt = bw * h, as_l / (bw * d), math.sqrt(fc)
    nu_esf = (nu * 1000.0) / ag
    mu_l = mu * 1000.0 if u == 1 else mu * 12.0
    print("\n[Paso 1] Propiedades: Ag={:.0f}, rho_w={:.5f}, Nu/Ag={:.3f}".format(ag, rho_w, nu_esf))

    if nu >= 0:
        f_ap = 1.0 + nu_esf / (14.0 if u == 1 else 2000.0)
        vc_ap = (0.17 if u == 1 else 2.0) * f_ap * rt * bw * d / 1000.0
        mm = mu_l - nu * ((4.0 * h - d) / 8.0)
        vc_max = (0.29 if u == 1 else 3.5) * rt * bw * d * math.sqrt(
            1.0 + nu_esf / (0.29 * rt if u == 1 else 3.5 * rt)) / 1000.0
        r = (vu * d) / mm if mm > 0 else 999.0
        vc_det = vc_max if mm <= 0 else min(vc_max, ((0.16 * rt + 17.0 * rho_w * r) if u == 1 else
                                                     (1.9 * rt + 2500.0 * rho_w * r)) * bw * d / 1000.0)
        print("[Paso 2] Compresion: Factor={:.4f}, Mm={:.2f}, Vc_max={:.2f}".format(f_ap, mm, vc_max))
    else:
        fac = max(0.0, 1.0 + nu_esf / (3.5 if u == 1 else 500.0))
        vc_ap = (0.17 if u == 1 else 2.0) * fac * rt * bw * d / 1000.0
        vc_det = vc_ap
        print("[Paso 2] Traccion: Factor = 1 + Nu/(c*Ag) = {:.4f}".format(fac))

    print("[Paso 3] Ec. Aproximada: Vc={:.2f} -> phi*Vc={:.2f}".format(vc_ap, phi * vc_ap))
    print("         Ec. Detallada : Vc={:.2f} -> phi*Vc={:.2f}".format(vc_det, phi * vc_det))
    pausar()

def friccion_torsion_mcft():
    print("\n=== 4. FRICCION / TORSION / MCFT ===")
    print("1: Cortante por Friccion | 2: Cortante + Torsion | 3: MCFT")
    sub = input("Sub-opcion (1/2/3): ")
    u = pedir_unidades()

    if sub == "1":
        vu = float(input("Cortante Vu (kN o kips): "))
        nu = float(input("Tension externa Nu (+tracc) [0]: ") or "0")
        th_g = float(input("Angulo grieta theta_c (deg, 0=horiz) [0]: ") or "0")
        al_f = float(input("Angulo acero con grieta alpha_f (deg) [90]: ") or "90")
        mu = float(input("Coef. friccion mu (1.4, 1.0, 0.7, 0.6): "))
        fy = float(input("fy refuerzo (MPa o psi): "))
        fc = float(input("f'c (MPa o psi): "))
        ac = float(input("Area plano de corte Ac (mm2 o in2): "))
        phi = float(input("phi [0.75]: ") or "0.75")

        tr, ar = math.radians(th_g), math.radians(al_f)
        v_pl = vu * math.cos(tr) + nu * math.sin(tr) if th_g > 0 else vu
        n_pl = -vu * math.sin(tr) + nu * math.cos(tr) if th_g > 0 else nu
        vn_req = v_pl / phi
        avf_v = (vn_req * 1000.0) / (fy * (mu * math.sin(ar) + math.cos(ar)))
        avf_n = max(0.0, (n_pl * 1000.0) / (phi * fy * math.sin(ar)))
        vn_max = (min(0.2 * fc * ac, (3.3 + 0.08 * fc) * ac, 11.0 * ac) if u == 1 else
                  min(0.2 * fc * ac, (480.0 + 0.08 * fc) * ac, 1600.0 * ac)) / 1000.0
        print("\n[Paso 1] En plano: Vu_p={:.2f}, Nu_n={:.2f}, Vn_req={:.2f} (Max={:.2f})".format(
            v_pl, n_pl, vn_req, vn_max))
        print("[Paso 2] Avf_corte = Vn_req/[fy*(mu*sin+cos)] = {:.2f}".format(avf_v))
        print("         An_tracc  = Nu_n/(phi*fy*sin)        = {:.2f}".format(avf_n))
        print("         => Area total Avf_tot = {:.2f} (mm2 o in2)".format(avf_v + avf_n))

    elif sub == "2":
        bw = float(input("Ancho bw (mm o in): "))
        h = float(input("Altura total h (mm o in): "))
        d = float(input("Altura efectiva d (mm o in): "))
        rec = float(input("Recubrimiento a eje estribo (mm o in): "))
        vu = float(input("Vu (kN o kips): "))
        tu = float(input("Torsion Tu (kN.m o in-kips): "))
        fc = float(input("f'c (MPa o psi): "))
        fyt = float(input("fyt (MPa o psi): "))
        phi = float(input("phi [0.75]: ") or "0.75")

        rt, acp, pcp = math.sqrt(fc), bw * h, 2.0 * (bw + h)
        x1, y1 = bw - 2.0 * rec, h - 2.0 * rec
        aoh, ao, ph = x1 * y1, 0.85 * x1 * y1, 2.0 * (x1 + y1)
        tu_n = tu * 1e6 if u == 1 else tu * 1000.0
        t_th = phi * (0.083 if u == 1 else 1.0) * rt * (acp * acp / pcp) / (1e6 if u == 1 else 1000.0)
        vc = (0.17 if u == 1 else 2.0) * rt * bw * d / 1000.0
        esf_comb = math.sqrt((vu * 1000.0 / (bw * d)) ** 2 + (tu_n * ph / (1.7 * aoh * aoh)) ** 2)
        esf_max = phi * ((vc * 1000.0 / (bw * d)) + (0.66 if u == 1 else 8.0) * rt)
        at_s = tu_n / (phi * 2.0 * ao * fyt)
        av_s = max(0.0, (vu - phi * vc) * 1000.0 / (phi * fyt * d))
        al_min = ((0.42 * rt * acp / fyt) if u == 1 else (5.0 * rt * acp / fyt)) - at_s * ph
        print("\n[Paso 1] Acp={:.0f}, pcp={:.0f}, Aoh={:.0f}, ph={:.0f}, phi*Tth={:.2f}".format(
            acp, pcp, aoh, ph, t_th))
        print("[Paso 2] Seccion: Esf_comb = {:.3f} <= Esf_max = {:.3f}".format(esf_comb, esf_max))
        print("[Paso 3] At/s(1r)={:.4f}, Av/s(2r)={:.4f} -> (Av+2At)/s={:.4f}".format(
            at_s, av_s, av_s + 2.0 * at_s))
        print("         Acero long Al = max(At/s*ph, Al_min) = {:.1f}".format(max(at_s * ph, al_min)))

    elif sub == "3":
        bw = float(input("bv (mm o in): "))
        d = float(input("d (mm o in): "))
        vu = float(input("Vu (kN o kips): "))
        mu = float(input("Mu (kN.m o ft-kips): "))
        as_l = float(input("As long (mm2 o in2): "))
        fc = float(input("f'c (MPa o psi): "))
        fyt = float(input("fyt (MPa o psi): "))
        av = float(input("Av estribo (mm2 o in2): "))
        phi = float(input("phi [0.75]: ") or "0.75")

        dv, es = 0.9 * d, 200000.0 if u == 1 else 29000000.0
        eps_s = max(0.0, ((mu * (1e6 if u == 1 else 12000.0)) / dv + vu * 1000.0) / (es * as_l))
        theta, beta = 29.0 + 3500.0 * eps_s, 4.8 / (1.0 + 750.0 * eps_s)
        vc = (0.083 if u == 1 else 1.0) * beta * math.sqrt(fc) * bw * dv / 1000.0
        vs_req = max(0.0, (vu - phi * vc) / phi)
        s_req = av * fyt * dv / (math.tan(math.radians(theta)) * vs_req * 1000.0) if vs_req > 0 else 999.0
        print("\n[Paso 1] Deformacion eps_s = (Mu/dv + Vu)/(Es*As) = {:.6f}".format(eps_s))
        print("[Paso 2] theta = 29 + 3500*eps_s = {:.2f} deg, beta = {:.3f}".format(theta, beta))
        print("[Paso 3] Vc = beta*sqrt(f'c)*bv*dv = {:.2f} (phi*Vc={:.2f})".format(vc, phi * vc))
        print("[Paso 4] s_req = Av*fyt*dv*cot(theta)/Vs = {:.2f}".format(s_req))
    pausar()

def menu():
    while True:
        print("\n==============================")
        print("  CORTANTE INTERMEDIO (NSR/ACI)")
        print("==============================")
        print("1. Viga: Zonas + Barras 45 deg")
        print("2. Vc Detallado (Vu*d/Mu) viga")
        print("3. Cortante + Carga Axial Nu")
        print("4. Friccion / Torsion / MCFT")
        print("0. Salir")
        op = input("Opcion: ")
        if op == "1":
            viga_zonas_dobl()
        elif op == "2":
            vc_detallado_viga()
        elif op == "3":
            cortante_axial()
        elif op == "4":
            friccion_torsion_mcft()
        elif op == "0":
            break

menu()

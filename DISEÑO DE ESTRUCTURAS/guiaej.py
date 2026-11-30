def pausar():
    input("\n[EXE] para continuar...")

EJERCICIOS = [
    # --- SEGURA FRANCO: CAP 3 (CORTANTE Y TORSION) Y CAP 4 (LONG. DESARROLLO) ---
    ("SEG", "3.1a", "Viga 0.30x0.50m (d=0.41m), L=8m, c=0.25m, w=21.44 kN/m, U=1.8, fc=21.1, fy=240: Disenar estribos verticales #2,#3,#4.",
     "cortint.py -> Op 1: viga_zonas_dobl() (y cortbas.py -> Op 2)"),
    ("SEG", "3.1b", "Misma viga Prob 3.1: Absorber exceso de cortante solo con barras longitudinales dobladas a 45 grados (Avt).",
     "cortint.py -> Op 1: viga_zonas_dobl() [seccion Barras 45 deg]"),
    ("SEG", "3.1c", "Misma viga Prob 3.1: Combinar estribos #2 @ 0.14m con barras dobladas a 45 grados para el cortante restante.",
     "cortint.py -> Op 1: viga_zonas_dobl() [ingresar s fijo=140mm]"),
    ("SEG", "3.2", "Misma viga Prob 3.1 (As=4863 mm2, rhow=0.0395): Calcular phi*Vc con ecuacion detallada (Vud/Mu) cada 0.50m.",
     "cortint.py -> Op 2: vc_detallado_viga() [paso dx=0.5m]"),
    ("SEG", "3.3", "Viga 0.35x0.35m (d=0.28m), L=3.35m, col=0.35m con losa en voladizo: Vu(d)=32.42 kN, Tu(d)=14.37 kN.m. Disenar cortante+torsion.",
     "cortint.py -> Op 4 (Sub 2): friccion_torsion_mcft()"),
    ("SEG", "4.1a", "Viga continua 2 luces (6.70m, 7.70m) y voladizo (1.85m), 0.60x0.45m (d=0.38m): Puntos de corte, anclaje PI y ld con Ktr.",
     "ldint.py -> Op 4: viga_continua_ld() + ldbas.py -> Op 1: ld_traccion()"),
    ("SEG", "4.1b", "Misma viga Prob 4.1: Verificar diametro maximo de barras positivas #5 en puntos de inflexion (ld <= Mn/Vu + la).",
     "ldint.py -> Op 2: chequeo_inflex_apoyo()"),

    # --- NILSON / DARWIN 15th ED: CAP 5 (SHEAR / CORTANTE) ---
    ("NIL", "Ex5.5", "Ejemplo 5.5: Viga con Vu=76 kips, Mu=115 ft-kips, b=14in, d=22in, As=4.0in2: Espaciamiento s por metodo MCFT.",
     "cortint.py -> Op 4 (Sub 3): friccion_torsion_mcft()"),
    ("NIL", "Ex5.6", "Ejemplo 5.6: Mensula/apoyo con Vu=100 kips, Nu=20 kips, grieta a 20 grados o 0 grados: Diseno por cortante-friccion Avf.",
     "cortint.py -> Op 4 (Sub 1): friccion_torsion_mcft()"),
    ("NIL", "5.1-5.5", "Probs 5.1 a 5.5: Viga b=12in, d=22in, fc=4000psi, fyt=60000psi, estribos #4 a varios s (8,12,24,6in) o sin ellos: Hallar phi*Vn.",
     "cortbas.py -> Op 1: cap_seccion()"),
    ("NIL", "5.6-5.7", "Probs 5.6 y 5.7: Viga b=15in, d=32in (o 16x22in), estribos #3/#4, varios Vu (40,90,150,350 kips): Hallar espaciamiento s.",
     "cortbas.py -> Op 2: esp_estribos()"),
    ("NIL", "5.8", "Prob 5.8: Viga simple L=22ft, bw=12in, d=24in, fc=4000psi, estribos #3 @ 12in: Carga uniforme ultima maxima wu por cortante.",
     "cortbas.py -> Op 3: carga_max_viga()"),
    ("NIL", "5.9", "Prob 5.9: Seleccionar bw y d=2*bw para Vu=25, 50, 100 kips con: a) sin estribos, b) Av_min, c) Vs=2*Vc.",
     "cortbas.py -> Op 4: dim_seccion()"),
    ("NIL", "5.10-5.11", "Probs 5.10 y 5.11: Viga 10x20in (d=17.5in), ln=15ft, 3#9, D=1.27, L=3.70 kips/ft: Disenar estribos #3 con Vc simp y detallado.",
     "cortint.py -> Op 1: viga_zonas_dobl() (5.10) y Op 2: vc_detallado_viga() (5.11)"),
    ("NIL", "5.12", "Prob 5.12: Viga T bw=14in, d=31in, ln=24ft, 6#10, D=2.67, L=5.36 kips/ft, fc=5000psi: Disenar estribos #4 y zonas.",
     "cortint.py -> Op 1: viga_zonas_dobl()"),
    ("NIL", "5.13-5.16", "Probs 5.13 a 5.16: Viga 11x16in, L=18ft, wu=5.3 kips/ft, Pu=12 kips, momentos extremos ML y MR: Estribos #3 con Vc simp y det.",
     "cortint.py -> Op 2: vc_detallado_viga()"),
    ("NIL", "5.17-5.18", "Probs 5.17 y 5.18: Viga de Prob 5.10 (10x20in) con compresion axial Nu=+88 kips (5.17) o traccion axial Nu=-44 kips (5.18).",
     "cortint.py -> Op 3: cortante_axial()"),
    ("NIL", "5.19-5.20", "Probs 5.19 y 5.20: Rediseno de vigas 5.10 y 5.12 usando la Teoria del Campo de Compresion Modificado (MCFT).",
     "cortint.py -> Op 4 (Sub 3): friccion_torsion_mcft()"),
    ("NIL", "5.21-5.22", "Probs 5.21 y 5.22: Mensula prefabricada con Vu=85 kips, Nu=17 kips, placa angulada o barras inclinadas: Cortante por friccion.",
     "cortint.py -> Op 4 (Sub 1): friccion_torsion_mcft()"),

    # --- NILSON / DARWIN 15th ED: CAP 6 (BOND, ANCHORAGE & DEVELOPMENT LENGTH) ---
    ("NIL", "Ex6.1", "Ejemplo 6.1: Barras sup #9 con epoxico e inf #8 sin epoxico, concreto liviano, estribos #4@5in: Hallar ld simp y general.",
     "ldbas.py -> Op 1: ld_traccion()"),
    ("NIL", "Ex6.2-6.3", "Ejemplos 6.2 y 6.3: Anclaje de barras #9 sup en columna de 15in con gancho estandar (ldh) o con cabeza (ldt).",
     "ldbas.py -> Op 2: ldh_gancho_cabeza()"),
    ("NIL", "Ex6.4", "Ejemplo 6.4: Viga simple con 5#10, cortar 2 barras, verificar ld, chequeo en apoyo y diseno de estribos adicionales (binder).",
     "ldint.py -> Op 1: corte_barras_viga() y Op 2: chequeo_inflex_apoyo()"),
    ("NIL", "Ex6.5", "Ejemplo 6.5: Empalme por traslapo a compresion de barras #11 con #10 en columna con estribos (lsc y ldc).",
     "ldbas.py -> Op 4 (Sub 2): empalmes_traslapo()"),
    ("NIL", "6.1-6.6", "Probs 6.1 a 6.6: Calcular ld en traccion para barras #6, #7, #8, #9 (inf/sup, recub libre, sep, sin/con epoxico, As_req/As_prov).",
     "ldbas.py -> Op 1: ld_traccion()"),
    ("NIL", "6.7-6.8", "Probs 6.7 y 6.8: Re-evaluar Probs 6.5 y 6.6 usando ganchos estandar de 90/180 grados (ldh) y barras con cabeza (ldt).",
     "ldbas.py -> Op 2: ldh_gancho_cabeza()"),
    ("NIL", "6.9", "Prob 6.9: Viga en voladizo L=96in, b=11in, d=21in con 2#11 anclada en columna de 20x18in: Verificar ld en viga, recta y con gancho.",
     "ldint.py -> Op 3: voladizo_columna()"),
    ("NIL", "6.10", "Prob 6.10: Viga simple L=28ft, wu=6.5 kips/ft, b=14in, d=23in, 4#10 (cortar 2#10): Punto de corte, chequeo apoyo y estribos binder.",
     "ldint.py -> Op 1: corte_barras_viga() y Op 2: chequeo_inflex_apoyo()"),
    ("NIL", "6.11", "Prob 6.11: Columna con 8#10 (arriba) empalmadas con 8#11 (abajo), fc=4000psi, fy=60000psi: Longitud traslapo con estribos y espiral.",
     "ldbas.py -> Op 4 (Sub 2): empalmes_traslapo()")
]

def mostrar_lista(filtro_libro=None, texto_busq=None):
    c = 0
    for lib, cod, enun, sol in EJERCICIOS:
        if filtro_libro and lib != filtro_libro:
            continue
        if texto_busq:
            t = texto_busq.lower()
            if (t not in cod.lower()) and (t not in enun.lower()) and (t not in sol.lower()):
                continue
        c += 1
        print("\n[{} {}] {}".format(lib, cod, enun))
        print("  -> SOLUCION: {}".format(sol))
        if c % 3 == 0:
            pausar()
    if c == 0:
        print("\nNo se encontraron ejercicios con ese criterio.")
    pausar()

def resumen_funciones():
    print("\n--- MAPA RAPIDO DE SCRIPTS Y FUNCIONES ---")
    print("1. cortbas.py (Cortante Basico):")
    print("   Op1 cap_seccion()    | Op2 esp_estribos()")
    print("   Op3 carga_max_viga() | Op4 dim_seccion()")
    print("2. cortint.py (Cortante Intermedio):")
    print("   Op1 viga_zonas_dobl()| Op2 vc_detallado_viga()")
    print("   Op3 cortante_axial() | Op4 friccion_torsion_mcft()")
    print("3. ldbas.py (Long. Desarrollo Basico):")
    print("   Op1 ld_traccion()    | Op2 ldh_gancho_cabeza()")
    print("   Op3 ldc_compresion() | Op4 empalmes_traslapo()")
    print("   Op5 guia_paso_a_paso_ld()")
    print("4. ldint.py (Long. Desarrollo Intermedio):")
    print("   Op1 corte_barras_viga()   | Op2 chequeo_inflex_apoyo()")
    print("   Op3 voladizo_columna()    | Op4 viga_continua_ld()")
    pausar()

def guia_paso_a_paso_ld():
    while True:
        print("\n=== GUIA PASO A PASO: LONG. DESARROLLO (NSR-10 C.12) ===")
        print("1. Identificar tipo de ejercicio (Barra vs Fleje)")
        print("2. Parte 1: Ejercicio de BARRA recta (ld, Pasos 1 a 7)")
        print("3. Parte 2: Ejercicio de FLEJE y Gancho ldh (Pasos 1 a 5)")
        print("0. Volver")
        sub = input("Seleccione (1/2/3/0): ")
        if sub == "1":
            print("\n--- COMO IDENTIFICAR EL EJERCICIO ---")
            print("1) Pide ld de una barra recta (dan fy, f'c, db,")
            print("   recubrimiento, estribos) -> Tipo: BARRA -> Ve a Parte 1.")
            print("2) Pide ldh de una barra con gancho estandar")
            print("   -> Tipo: BARRA CON GANCHO -> Ve a Parte 2, Paso 5.")
            print("3) Pide tipo de gancho, extension o diametro de doblado")
            print("   de un estribo -> Tipo: FLEJE -> Ve a Parte 2.")
            print("\nNOTA: En un ejercicio de barra, el fleje solo aporta")
            print("datos (Atr y s para calcular Ktr); su longitud no se calcula.")
            pausar()
        elif sub == "2":
            print("\n--- PARTE 1: EJERCICIO DE BARRA (ld) ---")
            print("Formula general (NSR-10 C.12-1):")
            print("  ld = [fy / (1.1*lam*sqrt(f'c))] * [psi_t*psi_e*psi_s / ((cb+Ktr)/db)] * db")
            print("Condiciones: (cb+Ktr)/db <= 2.5 y ld >= 300 mm.")
            print("Unidades: fy y f'c en MPa; todo lo demas en mm.")
            print("\n[Paso 1] Identifica los datos y db (mm):")
            print("  No.3(3/8\")=9.5 | No.4(1/2\")=12.7 | No.5(5/8\")=15.9")
            print("  No.6(3/4\")=19.1| No.7(7/8\")=22.2 | No.8(1\")=25.4")
            pausar()
            print("\n[Paso 2] Define los factores psi y lambda:")
            print("  - psi_t (ubicacion): 1.3 si es barra superior (>300 mm")
            print("    de concreto fresco debajo); 1.0 cualquier otro caso.")
            print("  - psi_e (epoxico): 1.0 sin epoxico; con epoxico 1.5")
            print("    (si recub < 3db o sep < 6db) o 1.2 (otros casos).")
            print("  - Producto: psi_t * psi_e <= 1.7.")
            print("  - psi_s (tamano): 0.8 (No.6 o menor); 1.0 (No.7 o mayor).")
            print("  - lambda (concreto): 1.0 concreto de peso normal.")
            pausar()
            print("\n[Paso 3] Calcula Ktr (efecto del refuerzo transversal):")
            print("  Ktr = 40 * Atr / (s * n)")
            print("  - Atr: area total del estribo dentro de 's'.")
            print("    Ej: 1 estribo * 2 ramas * 71 mm2 (#3) = 142 mm2.")
            print("  - s: separacion centro a centro de estribos (ej: 90 mm).")
            print("  - n: num barras desarrolladas en la misma fila (ej: 3).")
            print("  Ej: Ktr = 40*(142)/(90*3) = 21.04 mm.")
            pausar()
            print("\n[Paso 4] Determina cb (el MENOR entre):")
            print("  a) Dist. del centro de la barra a la cara mas cercana")
            print("     (recubrimiento libre + diam estribo + db/2), y")
            print("  b) Mitad de la separacion centro a centro entre barras.")
            print("  (En el ejemplo: cb = 40 mm).")
            print("\n[Paso 5] Calcula (cb + Ktr)/db y aplica el limite:")
            print("  Ej: (40 + 21.04)/22.2 = 2.75 > 2.5 -> SE USA 2.5.")
            print("  (Este es el paso clave que suelen preguntar en quices).")
            pausar()
            print("\n[Paso 6] Reemplaza en la formula:")
            print("  Ej (fy=420, f'c=21, sup psi_t=1.3, sin epox, #7 psi_s=1.0):")
            print("  ld = [420/(1.1*1*sqrt(21))] * [(1.3*1*1)/2.5] * 22.2")
            print("  ld = 83.3 * 0.52 * 22.2 = 962 mm (~970 mm).")
            print("\n[Paso 7] Verifica el minimo: ld >= 300 mm.")
            print("\n[Alternativa Simplificada C.12.2.2] (si sep libre >= db,")
            print("recub >= db y estribos minimos):")
            print("  - No.6 o menores: ld = [fy*psi_t*psi_e / (2.1*lam*sqrt(f'c))]*db")
            print("  - No.7 o mayores: ld = [fy*psi_t*psi_e / (1.7*lam*sqrt(f'c))]*db")
            pausar()
        elif sub == "3":
            print("\n--- PARTE 2: EJERCICIO DE FLEJE Y GANCHO (ldh) ---")
            print("Los flejes no se desarrollan rectos: se anclan con ganchos.")
            print("\n[Paso 1] Elige el tipo de gancho:")
            print("  - Gancho 90 deg: doblez 90 + extension recta.")
            print("  - Gancho 135 deg: obligatorio en estribos sismicos")
            print("    (DMO y DES), porque no se abre con el recubrimiento.")
            print("\n[Paso 2] Extension del gancho (C.7.1.3):")
            print("  - 90 deg (No.5 o menor) : 6*db, minimo 60 mm.")
            print("  - 90 deg (No.6 a No.8)  : 12*db.")
            print("  - 135 deg (No.5 o menor): 6*db, minimo 75 mm.")
            print("  - 135 deg sismico (conf): 6*db, minimo 75 mm.")
            pausar()
            print("\n[Paso 3] Diametro minimo de doblado:")
            print("  - Estribos No.3 a No.5            : 4*db.")
            print("  - Barras longitudinales No.3 a No.8: 6*db.")
            print("\n[Paso 4] Reglas de colocacion (C.12.13):")
            print("  - El estribo debe rodear una barra longitudinal en el doblez.")
            print("  - Llegar cerca de caras de traccion/compresion (respetar recub).")
            print("  - Cumplir separacion maxima: normalmente d/2 o 600 mm.")
            pausar()
            print("\n[Paso 5] Longitud desarrollo barra con gancho estandar (C.12.5):")
            print("  Aplica si piden ldh de barras con gancho (ej. en nudos):")
            print("  ldh = (0.24 * psi_e * fy / (lam * sqrt(f'c))) * db")
            print("  Condicion: ldh >= 8*db y ldh >= 150 mm.")
            print("  Se multiplica por factores reductores si cumple:")
            print("  - 0.7: si recub lateral >= 65 mm y recub extension")
            print("         >= 50 mm (en gancho de 90 deg).")
            print("  - 0.8: si hay estribos con sep <= 3*db a lo largo de ldh.")
            pausar()
        elif sub == "0":
            break

def menu():
    while True:
        print("\n==============================")
        print(" GUIA DE EJERCICIOS Y SCRIPTS ")
        print("==============================")
        print("1. Ver Segura Franco (Cap 3 y 4)")
        print("2. Ver Nilson/Darwin (Cap 5 y 6)")
        print("3. Buscar por numero o palabra")
        print("4. Mapa de scripts y funciones")
        print("5. Guia Paso a Paso Quiz (C.12)")
        print("0. Salir")
        op = input("Opcion: ")
        if op == "1":
            mostrar_lista(filtro_libro="SEG")
        elif op == "2":
            mostrar_lista(filtro_libro="NIL")
        elif op == "3":
            q = input("Buscar (ej: 3.1, 5.10, 6.9, gancho): ")
            mostrar_lista(texto_busq=q)
        elif op == "4":
            resumen_funciones()
        elif op == "5":
            guia_paso_a_paso_ld()
        elif op == "0":
            break

menu()

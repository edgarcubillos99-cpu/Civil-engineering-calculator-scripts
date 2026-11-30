<h1 align="center">🧮 Scripts Casio FX-CG100 — Ingeniería civil</h1>

<p align="center">
  Programas en Python para la calculadora <b>Casio FX-CG100</b>:<br>
  hidráulica, canales, estructuras y demás asignaturas de la carrera.
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/MicroPython-Casio%20FX--CG100-blue?logo=python&logoColor=white">
  <img alt="Scripts" src="https://img.shields.io/badge/scripts-20-success">
  <img alt="Temas" src="https://img.shields.io/badge/temas-canales%20%7C%20estructuras%20%7C%20instalaciones-lightgrey">
</p>

---

## 📋 Índice

- 🔎 [Descripción general](#-descripción-general)
- 🚀 [Cómo pasar un script a la calculadora](#-cómo-pasar-un-script-a-la-calculadora)
- 📐 [Requisitos y notas de uso](#-requisitos-y-notas-de-uso)
- 📁 [Organización del repositorio](#-organización-del-repositorio)
- 📚 [Catálogo de scripts](#-catálogo-de-scripts)
- 📌 [Descripción de scripts](#-descripción-de-scripts)
- 💡 [Cómo añadir un script nuevo](#-cómo-añadir-un-script-nuevo)

---

## 🔎 Descripción general

Cada script explica primero qué problema resuelve, pide los datos por consola y muestra el **procedimiento paso a paso** junto con los resultados en pantalla.

El objetivo es tener en la calculadora las mismas herramientas y tablas que se usan en clase y en exámenes, sin depender de hojas de cálculo.

| | |
|---|---|
| 🎯 **Uso** | Cálculos y procedimientos paso a paso directamente en la FX-CG100 |
| 🐍 **Lenguaje** | MicroPython (intérprete Python de Casio) |
| 💾 **Memoria** | Los `.py` van a la *Storage Memory* (~4,5 MB) |
| 🧩 **Dependencias** | Ninguna: cada script es independiente |

---

## 🚀 Cómo pasar un script a la calculadora

**1. Conectar** la FX-CG100 al PC por USB. En la pantalla de la calculadora elige el modo **USB Flash Drive** (memoria de almacenamiento); aparecerá como una unidad extraíble de unos 4,5 MB.

**2. Copiar** el archivo `.py` **a la raíz** de esa unidad. La app Python solo lista los archivos de la raíz: si lo dejas dentro de una carpeta, no lo verás.

En Linux, con la calculadora montada en `/media/$USER/disk`:

```bash
cp "DISEÑO DE CANALES/manning.py" "DISEÑO DE CANALES/discanal.py" "DISEÑO DE CANALES/guiacan.py" /media/$USER/disk/
rm -rf /media/$USER/disk/.Trash-1000   # el gestor de archivos deja basura al borrar
sync && gio mount -u /media/$USER/disk # expulsar de forma segura
```

**3. Desconectar** el USB y salir del modo memoria en la calculadora.

**4. Ejecutar:** abre el menú **Python**, sitúate sobre el archivo y pulsa `Run` (`F1` / `EXE`) directamente desde la lista, o ábrelo con `tools` → `file` → `open` y luego `tools` → `Run`.

**5. Introducir** los datos cuando se pidan y leer el procedimiento y resultados en pantalla.

---

## 📐 Requisitos y notas de uso

> [!IMPORTANT]
> Estas cinco reglas son la causa habitual de que un script "no se ejecute" o lance error al abrirlo.

| | Regla | Detalle |
|---|---|---|
| 🔤 | **Solo ASCII** | Nada de tildes ni `ñ`, tampoco en los comentarios. MicroPython de Casio falla al abrir archivos con caracteres acentuados. Escribe `Calculos`, `seccion`, `regimen` |
| ✂️ | **Nombre corto** | Máximo 8 caracteres antes del `.py`, sin espacios ni acentos (`manning.py`, `discanal.py`, `guiacan.py`) |
| 📏 | **Máximo 300 líneas** | El editor de Python de la Casio FX-CG100 admite como máximo **300 líneas** por archivo `.py` (y 255 caracteres por línea). Si un script supera 300 líneas, lanza el error **`Invalid Data Size`** (`invaliddatasize`) |
| 📂 | **En la raíz** | De la memoria de almacenamiento, nunca en subcarpetas |
| 💾 | **Archivo guardado** | Comprueba que no pesa 0 bytes (`ls -l`); un buffer sin guardar en el editor copia un archivo vacío |

> [!TIP]
> Otras notas:
> - Usa punto decimal (`1.6`, no `1,6`).
> - Unidades del SI: m, m³/s, m/s (`discanal.py`, `fgv.py`, `pasodir.py` y `pasoest.py` también aceptan unidades inglesas ft, ft³/s y ft/s).
> - Los scripts son independientes: puedes llevar solo los que necesites.
> - La app **Memory** solo muestra 200 archivos por carpeta: ese es el tope práctico de scripts en la raíz.

---

## 📁 Organización del repositorio

Los archivos se agrupan por tema, no por número de práctica. Así se pueden añadir scripts sin reestructurar el repositorio:

```text
scripts-para-la-u/
├── README.md                   → esta documentación
├── DISEÑO DE CANALES/          → flujo en canales abiertos y diseño
│   ├── froude.py               → número de Froude y régimen del flujo
│   ├── E_especifica.py         → curva de energía específica (E-y)
│   ├── E_espf.py               → versión de nombre corto (8 chars) de E_especifica
│   ├── manning.py              → flujo uniforme por Manning paso a paso (b, yn, Q y relación Q-y)
│   ├── discanal.py             → diseño de canales y bordes libres paso a paso (Velocidad Permisible, Sección Óptima y Fuerza Tractiva)
│   ├── fgv.py                  → flujo gradualmente variado (perfiles M/S/C/H/A, lago-canal y resalto/secuente)
│   ├── pasodir.py              → método de paso directo (FGV) paso a paso y tabla de perfil
│   ├── pasoest.py              → método de paso estándar (FGV) por tramos, cotas y ubicación de resalto
│   ├── guiacan.py              → guía de procedimientos y tablas de diseño (Chow, USACE, Ranga Raju, Gupta, USBR)
│       ├── fig9_3.csv          → ángulo de reposo vs diámetro de partícula (USBR)
│       ├── fig9_4.csv          → esfuerzo cortante admisible tau_p vs diámetro en no cohesivos (USBR)
│       ├── fig9_5.csv          → esfuerzo cortante admisible tau_p vs relación de vacíos en cohesivos (USBR)
│       ├── tab4_1.csv          → coeficientes de rugosidad n de Manning (Chow)
│       ├── tab9_1.csv          → borde libre según caudal Q (Ranga Raju)
│       ├── tab9_2.csv          → taludes laterales sugeridos (Fortier & Scobey)
│       └── tab9_3.csv          → velocidades máximas permisibles (USACE)
├── DISEÑO DE ESTRUCTURAS/      → acero de refuerzo, vigas, cortante y long. de desarrollo
│   ├── barras.py               → consulta ASTM y config. económica
│   ├── asdviga.py              → diseño/revisión de viga por ASD
│   ├── cortbas.py              → diseño de cortante básico (NSR-10 / ACI 318, SI y US)
│   ├── cortint.py              → diseño de cortante intermedio (zonas, barras a 45°, Vc detallado, axial, fricción, torsión, MCFT)
│   ├── ldbas.py                → longitud de desarrollo básica (tracción, gancho, cabeza, compresión y empalmes)
│   ├── ldint.py                → longitud de desarrollo intermedia (corte de barras, chequeo Mn/Vu+la, voladizo, viga continua)
│   └── guiaej.py               → índice interactivo de enunciados de ejercicios (Segura y Nilson) y función que los resuelve
├── DISEÑO DE INSTALACIONES/    → instalaciones hidrosanitarias, ventilación y aguas lluvias (NTC 1500)
│   ├── redsan.py               → red sanitaria paso a paso: caudal residual (UD y Fs), ramales (Manning inv), fuerza tractiva y cajas/pozos
│   ├── bajvent.py              → bajantes sanitarias (r=7/24, Vt, LT), columna de ventilación (Q_aire, Le) y bajantes de aguas lluvias (A_max)
│   ├── aguapot.py              → red de agua potable (Hazen-Williams, Flamant, Darcy, Bernoulli, VRP) y guía teórica del parcial
│   ├── parcial.py              → desarrollo paso a paso del componente práctico del parcial (2.1 Sanitaria, 2.2 Ventilación, 2.3 Lluvias) e índice
│   └── parsan.py               → script 100% dedicado al parcial del cuaderno (WhatsApp.pdf, Págs. 1 a 20: ramales apto, BAR 1..5, Moody, colectores 1er piso, cajas tR=20s y lluvias)
└── HIDRÁULICA/                 → (próximos)
```

Nombres de archivo en `snake_case`, en minúsculas, con extensión `.py`.

---

## 📚 Catálogo de scripts

| 🗂 Tema | 📄 Script | ⚙️ Qué calcula |
|---------|-----------|----------------|
| 🌊 Diseño de canales | [`froude.py`](DISEÑO%20DE%20CANALES/froude.py) | Número de Froude y régimen del flujo (subcrítico / crítico / supercrítico) para sección rectangular, trapezoidal, triangular o circular |
| 🌊 Diseño de canales | [`E_especifica.py`](DISEÑO%20DE%20CANALES/E_especifica.py) | Tabla de energía específica `E` frente al tirante `y` (curva E–y) para sección rectangular, trapezoidal, triangular o circular |
| 🌊 Diseño de canales | [`manning.py`](DISEÑO%20DE%20CANALES/manning.py) | Flujo uniforme con la ecuación de Manning paso a paso: dimensionamiento de base `b`, relación `Q–y` sin conocer `n` ni `S0`, tirante normal `yn` y cálculo directo de `Q` y `V` |
| 🌊 Diseño de canales | [`discanal.py`](DISEÑO%20DE%20CANALES/discanal.py) | Diseño de canales paso a paso con borde libre: Velocidad Máxima Permisible en SI o ft, Sección Hidráulicamente Óptima y Fuerza Tractiva |
| 🌊 Diseño de canales | [`fgv.py`](DISEÑO%20DE%20CANALES/fgv.py) | Flujo Gradualmente Variado (FGV) en sección rectangular, trapezoidal o triangular (SI o ft): clasificación de perfiles (`yc`, `yn`, `Sc`, `dy/dx`), problema Lago–Canal (`Eup → Q, yn, yc`) y tirante secuente / resalto hidráulico por función Momentum |
| 🌊 Diseño de canales | [`pasodir.py`](DISEÑO%20DE%20CANALES/pasodir.py) | Método de Paso Directo (FGV) para canales rectangulares, trapezoidales o triangulares (SI o ft): cálculo detallado paso a paso (`y1 → y2`) o perfil completo en `N` pasos con tabla y distancia acumulada |
| 🌊 Diseño de canales | [`pasoest.py`](DISEÑO%20DE%20CANALES/pasoest.py) | Método de Paso Estándar (FGV) para canales rectangulares, trapezoidales o triangulares (SI o ft): perfil `y(x)` en `N` tramos de longitud `Δx`, tramo individual con cotas `z1, z2` y ubicación de resalto hidráulico (M3 + M2) |
| 🌊 Diseño de canales | [`guiacan.py`](DISEÑO%20DE%20CANALES/guiacan.py) | Guía interactiva de procedimientos paso a paso y tablas de consulta: `n` de Manning (Tabla 4-1), bordes libres (Tabla 9-1), taludes (Tabla 9-2), velocidades máximas (Tabla 9-3), limo y esfuerzo cortante (Tabla 9-4 y Figs. 9-3 a 9-5) |
| 🏛️ Diseño de estructuras | [`barras.py`](DISEÑO%20DE%20ESTRUCTURAS/barras.py) | Consulta de barras ASTM y configuración económica de refuerzo a flexión: cubre el `As` mínimo con el menor peso |
| 🏛️ Diseño de estructuras | [`asdviga.py`](DISEÑO%20DE%20ESTRUCTURAS/asdviga.py) | Viga rectangular por ASD: `As` (Viète), sección económica, revisión, capacidad `Mr` y `w` de viga simple |
| 🏛️ Diseño de estructuras | [`cortbas.py`](DISEÑO%20DE%20ESTRUCTURAS/cortbas.py) | Cortante básico (SI/US): capacidad `φVn`, espaciamiento de estribos `s` y `s_max`, carga uniforme máxima `wu` y dimensionamiento `bw, d` |
| 🏛️ Diseño de estructuras | [`cortint.py`](DISEÑO%20DE%20ESTRUCTURAS/cortint.py) | Cortante intermedio (SI/US): zonificación de viga + barras dobladas a 45°, `Vc` detallado (`Vud/Mu`), carga axial `Nu`, cortante-fricción, torsión y MCFT |
| 🏛️ Diseño de estructuras | [`ldbas.py`](DISEÑO%20DE%20ESTRUCTURAS/ldbas.py) | Longitud de desarrollo básica (SI/US): tracción recta (`ld` simplificada y general con `Ktr`), ganchos (`ldh`), cabeza (`ldt`), compresión (`ldc`) y empalmes |
| 🏛️ Diseño de estructuras | [`ldint.py`](DISEÑO%20DE%20ESTRUCTURAS/ldint.py) | Longitud de desarrollo intermedia (SI/US): puntos de corte de barras + estribos adicionales (*binder*), chequeo `ld ≤ 1.3 Mn/Vu + la`, voladizo-columna y viga continua |
| 🏛️ Diseño de estructuras | [`guiaej.py`](DISEÑO%20DE%20ESTRUCTURAS/guiaej.py) | Buscador e índice en calculadora de todos los ejercicios de Segura Franco (Cap. 3 y 4) y Nilson/Darwin (Cap. 5 y 6) con el script y función que los resuelve |
| 🚰 Diseño de instalaciones | [`redsan.py`](DISEÑO%20DE%20INSTALACIONES/redsan.py) | Red sanitaria paso a paso (NTC 1500): caudal por `UD` o simultaneidad `Fs`, ramales por Manning invertido, relaciones `Q/Qo` y fuerza tractiva `τo`, cajas/pozos y cotas |
| 🚰 Diseño de instalaciones | [`bajvent.py`](DISEÑO%20DE%20INSTALACIONES/bajvent.py) | Bajantes sanitarias (`r = 7/24`, `Q_bar`, `Ø_bar`, velocidad terminal `Vt` y longitud terminal `LT`), ventilación (`Q_aire`, `Le`) y área máxima `A_max` en bajante de lluvias |
| 🚰 Diseño de instalaciones | [`aguapot.py`](DISEÑO%20DE%20INSTALACIONES/aguapot.py) | Red de agua potable (continuidad, Hazen-Williams, Flamant, Darcy-Weisbach, pérdidas menores `hl`, Bernoulli y chequeo de VRP) y guía teórica del parcial |
| 🚰 Diseño de instalaciones | [`parcial.py`](DISEÑO%20DE%20INSTALACIONES/parcial.py) | Resolución paso a paso del componente práctico del Parcial Final (2.1 Red Sanitaria + Bajante, 2.2 Ventilación, 2.3 Sistema de Aguas Lluvias) e índice de funciones |
| 🚰 Diseño de instalaciones | [`parsan.py`](DISEÑO%20DE%20INSTALACIONES/parsan.py) | Script dedicado al parcial del cuaderno (`WhatsApp.pdf`, Págs. 1–20): ramales de apto tipo con Tabla Pág. 2 y PVC Pág. 5, bajantes `BAR 1..5` (`N-1` pisos), ventilación con Reynolds/Moody, red 1er piso, cajas (`tR=20s`) y lluvias |

---

## 📌 Descripción de scripts

### 🌊 `froude.py` — Régimen de flujo (Froude)

Determina si el flujo en un canal es **subcrítico** (`Fr < 1`), **crítico** (`Fr = 1`) o **supercrítico** (`Fr > 1`).

> [!WARNING]
> Los canales son típicos, o sea simétricos. No usar si el objetivo es un canal trapezoidal o triangular con dos pendientes (`z`) diferentes.

**📥 Datos según la sección**

| Sección | Datos que pide |
|---------|----------------|
| ▭ Rectangular | Caudal `Q`, tirante `y`, ancho de solera `b` |
| ⏢ Trapezoidal | `Q`, `y`, `b`, talud `z` (horizontal:vertical) |
| 🔻 Triangular | `Q`, `y`, talud `z` |
| ⭕ Circular | `Q`, `y`, diámetro `d0` |

**📤 Salida:** área `A`, ancho superficial `T`, profundidad hidráulica `D = A/T`, velocidad `V = Q/A` y número de Froude `Fr = V / √(gD)` con `g = 9.81 m/s²`.

**🚧 Aviso:** si en sección circular el tirante iguala o supera el diámetro, avisa de flujo a presión y termina.

<br>

### 🌊 `E_especifica.py` (y `E_espf.py`) — Curva de energía específica

Genera una **tabla de puntos** de la curva energía específica–tirante (`E`–`y`) para un caudal fijo. Sirve para dibujar a mano o localizar el mínimo de `E` (tirante crítico) mirando los valores.

> [!WARNING]
> Los canales son típicos, o sea simétricos. No usar si el objetivo es un canal trapezoidal o triangular con dos pendientes (`z`) diferentes.

**📥 Datos según la sección**

| Sección | Datos que pide |
|---------|----------------|
| ▭ Rectangular | Caudal `Q`, ancho de solera `b` |
| ⏢ Trapezoidal | `Q`, `b`, talud `z` (horizontal:vertical) |
| 🔻 Triangular | `Q`, talud `z` |
| ⭕ Circular | `Q`, diámetro `d0` |

Después pide el **rango de la gráfica**: tirante inicial `y`, tirante final y tamaño del paso. Recorre ese intervalo y, para cada `y`, calcula el área `A` y la energía específica.

**📤 Salida:** columnas `y (m)` y `E (m)`, con `E = y + Q² / (2 g A²)` y `g = 9.81 m/s²`.

**🚧 Aviso:** si en sección circular el tirante llega al diámetro, imprime `Tubo Lleno` en esa fila y sigue con el siguiente paso.

> [!NOTE]
> `E_espf.py` contiene el mismo programa pero con nombre de 6 caracteres para copiarlo directamente a la calculadora sin renombrar.

<br>

### 🌊 `manning.py` — Flujo uniforme y ecuación de Manning (Paso a paso)

Resuelve problemas de **flujo uniforme** explicando primero qué busca el ejercicio, pidiendo los datos y detallando en pantalla cada paso del desarrollo algebraico y numérico.

**📥 Opciones del menú y datos que pide**

| Opción | Qué resuelve | Datos que pide |
|--------|--------------|----------------|
| **1. Hallar base `b`** | Calcula el ancho de solera `b` necesario en un canal rectangular (`m = 0`) o trapezoidal (`m > 0`) | `Q` (m³/s), `n`, pendiente `S0`, tirante `yn` (m), talud `m` (`0` = rectangular) |
| **2. Sin `n` ni `S0` (Relación Q–y)** | Cuando `n` y `S0` no se conocen pero son constantes en el mismo canal, despeja la constante `K = √S0 / n = Q1 / (A1 R1^(2/3))` para hallar: **a)** el caudal `Q2` a un nuevo tirante `y2`, y **b)** el tirante `y3` para un nuevo caudal `Q3` (p. ej. la mitad del caudal) | `b` (m), `m` (`0` = rect.), caudal base `Q1` (m³/s), tirante base `y1` (m), nuevo tirante `y2` (m), nuevo caudal `Q3` (`0` usa automáticamente `Q1 / 2`) |
| **3. Hallar tirante `yn`** | Calcula la profundidad normal `yn` conociendo la base `b` | `Q` (m³/s), `n`, `S0`, `b` (m), `m` (`0` = rect.) |
| **4. Calcular `Q` y `V` directo** | Calcula área `A`, perímetro `P`, radio hidráulico `R`, velocidad `V` y caudal `Q` | `b` (m), `yn` (m), `m`, `n`, `S0` |

**📤 Desarrollo paso a paso que muestra en pantalla**

- **Opción 1 (Hallar base `b`):**
  1. Plantea las ecuaciones de `A(b)`, `P(b)` y `R(b) = A/P` sustituyendo `yn`.
  2. Despeja el factor de sección requerido por Manning: `A · R^(2/3) = (Q · n) / √S0`.
  3. Plantea `A^(5/3) / P^(2/3) = Factor` y resuelve numéricamente para `b` (ej. para `Q=9, n=0.013, S0=0.0005, yn=1.60, m=0` entrega `b = 3.6402 m`).
  4. Comprueba `A`, `P`, `R`, `V` y `Q`.
- **Opción 2 (Relación Q–y sin `n` ni `S0`):**
  1. Calcula `A1`, `P1`, `R1`, `Z1 = A1 · R1^(2/3)` y la constante `K = √S0 / n = Q1 / Z1`.
  2. **Inciso a):** Con `y2`, calcula `A2`, `P2`, `R2`, `Z2` y obtiene `Q2 = K · Z2` (ej. para `y2 = 0.75 m` entrega `Q2 = 2.7294 m³/s`).
  3. **Inciso b):** Con `Q3`, halla `Z3 = Q3 / K`, plantea la ecuación en función de `y3` y resuelve `y3` (ej. para `Q3 = 5 m³/s` entrega `y3 = 1.0431 m`).

<br>

### 🌊 `discanal.py` — Diseño de canales en flujo uniforme (Paso a paso)

Diseña la sección transversal completa de un canal (`b`, `y`, borde libre `BL` según la Tabla 9-1 de Ranga Raju, altura total `H = y + BL` y espejo de agua `T`) explicando cada paso del procedimiento.

**📥 Opciones del menú y datos que pide**

| Opción | Método de diseño | Datos que pide |
|--------|------------------|----------------|
| **1. Vel. Max. Permisible** | **Método de la velocidad máxima permisible (Guía PDF 1):** diseña un canal erosionable sin superar `Vmax`, verifica Froude y Manning | Sistema de unidades (`1` = SI en m, `2` = Inglés en ft), `Q`, `Vmax`, `n`, `S0`, talud `z` |
| **2. Secc. Hidr. Optima** | **Método de la sección hidráulicamente óptima (máxima eficiencia):** minimiza el perímetro mojado cumpliendo `R = y / 2`, verifica Froude y Manning | `Q` (m³/s), `n`, `S0`, talud `z` (`0` = rectangular óptimo, `-1` = trapezoidal con talud óptimo `z = 1/√3`, `> 0` = talud fijo) |
| **3. Fuerza Tractiva (PDF 2)** | **Método del esfuerzo cortante permisible (Guía PDF 2):** diseña por fuerza tractiva en los taludes (`0.76 γ y S0 = K τp`) y verifica el fondo (`γ y S0 ≤ τp`), Froude y Manning | `Q` (m³/s), `n`, `S0`, `m`, esfuerzo admisible `tau_p` (N/m²), ángulo de reposo `phi` (grados; `0` si es cohesivo) y factor de sinuosidad (`0` = 1.0 canal recto) |

**📤 Desarrollo paso a paso que muestra en pantalla**

- **Opción 1 (Velocidad Máxima Permisible):**
  1. Si se eligen unidades inglesas (`ft³/s` y `ft/s`), convierte primero `Q` y `V` al SI (`1 ft = 0.3048 m`) y muestra los resultados en cada paso **tanto en metros (m) como en pies (ft)** (incluyendo una nota con `ku = 1.49` directo en pies).
  2. Calcula `R = (V · n / √S0)^(3/2)` de Manning y `A = Q / V` de continuidad.
  3. Calcula el perímetro mojado `P = A / R`.
  4. Despeja `b = P - 2y√(1+m²)`, lo sustituye en `A = (b + my)y` para formar la cuadrática `Cm · y² - P · y + A = 0` (con `Cm = 2√(1+m²) - m`), muestra el discriminante, ambas raíces `(y1, b1)` y `(y2, b2)` y selecciona la raíz físicamente válida (`b > 0`). Por ejemplo, para `Q=74 ft³/s, V=2.80 ft/s, n=0.021, S0=0.0009, z=2.0` entrega `y = 0.6712 m (2.202 ft)` y `b = 2.3157 m (7.597 ft)`.
  5. Asigna el borde libre `BL` de la Tabla 9-1 (`BL = 0.75 m`) y calcula `H = y + BL = 1.4212 m (4.663 ft)`.
- **Opción 2 (Sección Hidráulicamente Óptima):**
  1. Obtiene las relaciones óptimas en función de `y`: `b = 2y(√(1+m²) - m) = cb · y`, `A = (2√(1+m²) - m)y² = cA · y²`, `P = 2 cA · y` y `R = y / 2 = 0.5 y`.
  2. Sustituye `A` y `R` en Manning: `(cA · y²)(0.5 y)^(2/3) = (Q · n) / √S0`.
  3. Despeja `y`, `b`, `A`, `P`, `R` y `V`. Por ejemplo, para `Q=7 m³/s, n=0.015, S0=0.0006, z=1.25` entrega `y = 1.5974 m` y `b = 1.1207 m`.
  4. Suma el borde libre de la Tabla 9-1 (`BL = 0.75 m`) obteniendo `H = 2.3474 m`.
- **Opción 3 (Guía PDF 2 — Fuerza Tractiva):**
  1. Ajusta `tau_p` por sinuosidad.
  2. Calcula el ángulo del talud `θ = atan(1/m)` y el factor de reducción `K = √(1 - sin²θ / sin²φ)` para obtener `tau_p(lados) = K · tau_p`.
  3. Iguala `0.76 · γ · y · S0 = tau_p(lados)` (con `γ = 9810 N/m³`) y despeja `y`.
  4. Con `y` fijo, despeja `b` de la ecuación de Manning.
  5. Verifica que en el fondo `tau_fondo = γ · y · S0 ≤ tau_p` y añade `BL` de la Tabla 9-1.

<br>

### 🌊 `fgv.py` — Flujo Gradualmente Variado (Perfiles, Lago–Canal y Resalto)

Herramienta paso a paso para problemas de **Flujo Gradualmente Variado (FGV)** en canales **rectangulares (`z = 0`)**, **trapezoidales (`b > 0, z > 0`)** o **triangulares (`b = 0, z > 0`)**, en **SI (`m`)** o **Inglés (`ft`, `Cm = 1.49`, `g = 32.2`)**.

**📥 Opciones del menú y datos que pide**

| Opción | Qué resuelve | Datos que pide |
|--------|--------------|----------------|
| **1. Clasificar perfil** | Halla `yc`, `yn`, pendiente crítica `Sc`, tipo de pendiente (`M`, `S`, `C`, `H`, `A`), perfil (`M1..A3`), `dy/dx` y sentido de cálculo | Unidades (`1`=SI, `2`=ft), `b`, `z`, `Q`, `n`, `S0` (acepta `≤ 0`), tirante `y` (`0` para omitir) |
| **2. Problema Lago–Canal** | Determina `Q`, `yn` y `yc` conocida la energía del lago `Eup` sobre la solera de entrada; verifica si el canal es suave (`yn > yc`, perfil M) o de control crítico en la entrada (`yn ≤ yc`, perfil S2) | Unidades, `b`, `z`, `n`, `S0`, energía del lago `Eup` |
| **3. Tirante secuente / Resalto** | Calcula el tirante conjugado `y2` mediante la función Momentum `M = Q²/(gA) + ȳA` (válida para rect, trap y triang; muestra también Belanger si es rectangular) y la pérdida de energía `ΔE` | Unidades, `b`, `z`, `Q`, tirante conocido `y1` (supercrítico o subcrítico) |

<br>

### 🌊 `pasodir.py` — Método de Paso Directo (FGV)

Calcula la distancia `Δx` entre tirantes conocidos integrando `Δx = (E2 − E1) / (S0 − Sfm)` con `Sfm = (Sf1 + Sf2) / 2` para secciones **rectangulares**, **trapezoidales** o **triangulares** (SI o Inglés).

**📥 Opciones del menú y datos que pide**

| Opción | Qué resuelve | Datos que pide |
|--------|--------------|----------------|
| **1. Un paso detallado (`y1 → y2`)** | Muestra el desarrollo completo de un solo tramo (`A`, `P`, `R`, `V`, `E`, `Sf`, `ΔE`, `Sfm`, `S0 − Sfm` y `Δx` con sentido) | Unidades, `b`, `z`, `Q`, `n`, `S0`, `y1`, `y2` |
| **2. Perfil completo (`N` pasos)** | Recorre desde `y_ini` hasta `y_fin` en `N` incrementos iguales `Δy`, mostrando tabla resumen o detalle paso a paso con pausa `[Enter]` y longitud acumulada `x` | Unidades, `b`, `z`, `Q`, `n`, `S0`, `y_ini`, `y_fin`, `N`, modo (`1`=Tabla, `2`=Detalle) |

<br>

### 🌊 `pasoest.py` — Método de Paso Estándar (FGV)

Calcula el tirante desconocido `y(x)` a distancias conocidas `Δx` resolviendo la ecuación de energía `z2 + y2 + V2²/(2g) = z1 + y1 + V1²/(2g) − Sfm · Δx` sobre la rama del régimen correspondiente (subcrítico o supercrítico) en secciones **rectangulares**, **trapezoidales** o **triangulares** (SI o Inglés).

**📥 Opciones del menú y datos que pide**

| Opción | Qué resuelve | Datos que pide |
|--------|--------------|----------------|
| **1. Perfil en `N` tramos (`Δx, S0`)** | Calcula `y(x)` y `H(x)` a lo largo de una longitud `L` dividida en `N` tramos (aguas abajo o aguas arriba), en modo tabla o detallado con verificación `H2 = H1 − hf` | Unidades, `b`, `z`, `Q`, `n`, `S0`, `y1`, `L`, `N`, sentido, cota inicial `z0`, modo |
| **2. Un tramo con cotas (`z1, z2`)** | Resuelve un tramo individual dadas las cotas de fondo `z1`, `z2` y la distancia `L`, mostrando `S0`, `H1`, `y2`, `Sf1`, `Sf2`, `Sfm` y la verificación de energía | Unidades, `b`, `z`, `Q`, `n`, `z1`, `z2`, `L`, sentido, `y1` |
| **3. Ubicar resalto (`M3 + M2` en `L`)** | Calcula el perfil supercrítico aguas abajo (desde `x = 0`), su curva de tirantes secuentes `y_seq` y el perfil subcrítico aguas arriba (desde `x = L`), e interpola el punto exacto `x` del resalto hidráulico | Unidades, `b`, `z`, `Q`, `n`, `S0`, `L`, `y0` (`< yc`), `yL` (`0` = caída libre `yc`), `N` |

<br>

### 🌊 `guiacan.py` — Guía de procedimientos y tablas de diseño

Script interactivo de consulta rápida para llevar las **guías de procedimiento, fórmulas y tablas de los PDFs**

**📋 Opciones de consulta**

| Opción | Contenido |
|--------|-----------|
| `1. Proc: Vel. Max. Permisible` | Los 5 pasos del procedimiento del PDF 1 y el despeje de la ecuación cuadrática `Cm · y² - P · y + A = 0` |
| `2. Proc: Fuerza Tractiva` | Los 5 pasos del procedimiento del PDF 2, factores de sinuosidad, ecuación de `K`, cortante en lados (`0.76 γ y S0`) y fondo (`γ y S0`) |
| `3. Proc: Secc. Optima y Manning` | Fórmulas de sección hidráulicamente óptima (`R = y/2`), relación a `n` y `S0` constantes (`K = √S0 / n`) y factores de conversión `ft ↔ m` |
| `4. Tabla 4-1: n de Manning` | Coeficientes `n` de Manning para metales, no metales y cauces naturales (Chow, 1959) |
| `5. Tablas 9-1 y 9-2: BL y Talud` | Borde libre recomendado según el caudal `Q` (Ranga Raju, 1983) y taludes laterales `m:1` según el material (Fortier & Scobey, 1926) |
| `6. Tablas 9-3, 9-4 y Figs 9-3..5` | Velocidades máximas permisibles (USACE, 1970), tamaño de partícula y factor de limo (Gupta, 1989) y guía de lectura de las Figuras 9-3 (`φ`), 9-4 (`τp` no cohesivo) y 9-5 (`τp` cohesivo) |

<br>

### 🏛️ `barras.py` — Acero de refuerzo (vigas)

Consulta la tabla ASTM de barras (diámetro en octavos de pulgada) o busca la **configuración más económica** para un `As` de diseño y un número de barras: la que cubre el área mínima y pesa menos (el acero se cotiza por kg/m).

> [!WARNING]
> No verifica separación, recubrimiento, capas ni longitud de desarrollo. Mezcla como máximo dos diámetros. En la configuración no usa `#2` (estribos / temperatura).

**📥 Datos según la opción**

| Opción | Datos que pide |
|--------|----------------|
| 1. Consultar barra | Número de barra (`2`–`11`, `14`, `18`) |
| 2. Config. optima | Área requerida `As` (mm²) y número de barras `n` |

**📤 Salida**

- Opción 1: diámetro de referencia, `d` (mm), `As` (mm²), perímetro `P` (mm) y masa `m` (kg/m).
- Opción 2: la combinación óptima y hasta dos alternativas, con `As` colocada, excedente `exc = As − As_req` y masa total `m` (kg/m).

<br>

### 🏛️ `asdviga.py` — Viga rectangular por ASD

Diseño, revisión y **capacidad** de viga rectangular a flexión por el **Método de los Esfuerzos Admisibles** (ASD): sección fisurada, comportamiento elástico lineal. Usa la **solución analítica de Viète** para la cuantía (no el algoritmo iterativo, que en la Casio sería lento).

> [!WARNING]
> Solo sección rectangular simplemente armada (acero a tracción). No calcula cortante, deflexión, adherencia ni acero a compresión. La carga uniforme `w` asume viga **simplemente apoyada** (`M = w L² / 8`).

**📥 Datos según la opción**

Materiales en todas: `f'c` (MPa), factor `kfc` (pon `0` para usar `0.45`, o sea `fc = 0.45 f'c`), `fs` (MPa) y `n = Es/Ec` (si pones `0`, pide `Es` y `Ec`).

| Opción | Datos que pide |
|--------|----------------|
| 1. Diseñar `As` | `M` (o `w` y `L`), ancho `b` (m), peralte efectivo `d` (m) |
| 2. Diseñar `d` (económica) | `M` (o `w` y `L`), `b` y recubrimiento al centroide `r` (m; `0` omite `h`); usa `ρ_b` |
| 3. Revisar sección | `M` (o `w` y `L`), `b`, `d` y `As` (mm²) |
| 4. Capacidad `Mr` | `b`, `d`, `As` (mm²) y `L` (m; `0` omite `w_max`) |

**📤 Salida**

- Opción 1: `k`, `j`, `ρ`, `ρ_b`, tipo (subreforzado / balanceado) y `As` (mm²).
- Opción 2: `d`, `h = d + r` si diste recubrimiento al centroide (`d'`), `R = ½ fc k_b j_b` y `As`.
- Opción 3: `Ms`, `Mc`, `M_all = min(Ms, Mc)`, esfuerzos reales `fs,r` y `fc,r` bajo `M`, y si **cumple**.
- Opción 4: `k`, `j`, `kd`, tipo (subreforzado / balanceado / sobrereforzado), `fc` si el acero llega a `fs`, `Ms`, `Mc`, `Mr` y `w_max` si hay `L`.

<br>

### 🏛️ `cortbas.py` — Diseño de cortante básico (NSR-10 / ACI 318)

Resuelve problemas fundamentales de cortante en vigas de concreto reforzado tanto en **unidades SI** (`MPa, mm, m, kN`) como en **unidades US** (`psi, in, ft, kips`).

| Opción | Función | Qué resuelve |
|--------|---------|--------------|
| `1. Capacidad de seccion phi*Vn` | `cap_seccion()` | Calcula `Vc`, `φVc`, `0.5φVc`, `Vs`, `φVs`, `φVn` y verifica `Vs_max`, `Av_min` y `s_max` |
| `2. Espaciamiento estribos s` | `esp_estribos()` | Clasifica la zona de cortante y calcula el espaciamiento requerido por resistencia y los topes por `Av_min` y geometría (`d/2` o `d/4`) |
| `3. Carga uniforme maxima wu` | `carga_max_viga()` | Calcula la carga uniforme mayorada máxima `wu` que resiste una viga simple evaluando en la sección crítica a `d` y en la cara del apoyo |
| `4. Dimensionar seccion bw y d` | `dim_seccion()` | Dimensiona `bw` y `d = k·bw` bajo 4 criterios: sin estribos (`Vu = 0.5φVc`), con `Av_min` (`Vu = φVc`), con `Vs = 2Vc` y sección mínima (`Vs = 4Vc`) |

<br>

### 🏛️ `cortint.py` — Diseño de cortante intermedio (NSR-10 / ACI 318)

Resuelve problemas de nivel intermedio: zonificación completa de estribos, barras longitudinales dobladas a 45°, ecuación detallada de `Vc`, carga axial, cortante por fricción, torsión combinada y método MCFT.

| Opción | Función | Qué resuelve |
|--------|---------|--------------|
| `1. Viga: Zonas + Barras 45 deg` | `viga_zonas_dobl()` | Cortante en el apoyo y a distancia `d`, longitudes `S` (`Vu > φVc`) y `S_tot` (`Vu > 0.5φVc`), área de barras dobladas a 45° (`Avt`) solas o combinadas con estribos |
| `2. Vc Detallado (Vu*d/Mu) viga` | `vc_detallado_viga()` | Tabla paso a paso a lo largo de la luz con carga uniforme `wu`, puntual central `Pu` y momentos extremos `ML, MR`, evaluando `Vud/Mu`, `φVc` detallado y `φVs` |
| `3. Cortante + Carga Axial Nu` | `cortante_axial()` | Calcula `Vc` y `φVc` con compresión axial (`Nu > 0`, `Mm` y ecuaciones aproximada/detallada) o tracción axial (`Nu < 0`) |
| `4. Friccion / Torsion / MCFT` | `friccion_torsion_mcft()` | Submenú: **1)** Cortante por fricción (`Avf` con grieta horizontal o inclinada `θc`), **2)** Cortante + Torsión (`Tth`, chequeo de sección, `At/s`, `(Av+2At)/s`, `Al`), **3)** Método MCFT (`εs, θ, β, Vc, s`) |

<br>

### 🏛️ `ldbas.py` — Longitud de desarrollo básica y empalmes (NSR-10 / ACI 318)

Calcula longitudes de desarrollo y empalmes en tracción y compresión en **SI** (`MPa, mm`) y **US** (`psi, in`).

| Opción | Función | Qué resuelve |
|--------|---------|--------------|
| `1. Traccion barras rectas (ld)` | `ld_traccion()` | Evalúa factores `ψt, ψe, ψs, λ`, término de confinamiento `(cb + Ktr)/db ≤ 2.5` y entrega `ld` tanto por la **ecuación simplificada** como por la **ecuación general** (con y sin reducción por `As_req/As_prov`) |
| `2. Gancho (ldh) y Cabeza (ldt)` | `ldh_gancho_cabeza()` | Calcula `ldh` para ganchos estándar de 90° y 180° (incluyendo diámetro de doblado, extensión de cola y altura total del gancho) y `ldt` para barras con cabeza (`Abrg ≥ 4Ab`) |
| `3. Compresion barras (ldc)` | `ldc_compresion()` | Calcula `ldc` básico y modificado en compresión con factores de confinamiento y exceso de acero |
| `4. Empalmes por traslapo` | `empalmes_traslapo()` | Submenú: **1)** Empalmes en tracción (Clase A = `1.0 ld` y Clase B = `1.3 ld`), **2)** Empalmes a compresión en columnas (`lsc` barra menor vs `ldc` barra mayor, con estribos `0.83` o espiral `0.75`) |
| `5. Guia Paso a Paso (C.12 Quiz)` | `guia_paso_a_paso_ld()` | Guía meramente descriptiva paso a paso (NSR-10 C.12) para el quiz: cómo identificar si es ejercicio de **Barra** (Parte 1, Pasos 1 a 7 + simplificada) o de **Fleje / Gancho `ldh`** (Parte 2, Pasos 1 a 5) |

<br>

### 🏛️ `ldint.py` — Longitud de desarrollo intermedia y detallado de vigas

Integra el diagrama de momentos con los puntos de corte de barras, estribos adicionales en zonas de corte, chequeo en apoyos/puntos de inflexión, voladizos y vigas continuas.

| Opción | Función | Qué resuelve |
|--------|---------|--------------|
| `1. Corte barras + Estribos` | `corte_barras_viga()` | Halla el punto teórico y real de corte (`x_teo - max(d, 12db)`), verifica si la longitud disponible cumple `≥ ld` y diseña los **estribos adicionales (*binder stirrups*)** al cortar barras en zona de tracción (`s ≤ d/(8βb)` en `0.75d`) |
| `2. Chequeo PI/Apoyo (Mn/Vu+la)` | `chequeo_inflex_apoyo()` | Verifica la condición de diámetro máximo en apoyos simples y puntos de inflexión (`ld ≤ 1.3 Mn/Vu + la` o `Mn/Vu + la`) |
| `3. Voladizo + Anclaje Columna` | `voladizo_columna()` | Verifica el desarrollo de barras superiores en una viga en voladizo (con `Ktr` de estribos) y su anclaje recto o con gancho de 90° dentro de la columna de apoyo |
| `4. Detallado Viga Continua` | `viga_continua_ld()` | Calcula longitudes de corte y extensión de refuerzo negativo (`max(d, 12db, ln/16)` más allá del PI) y positivo en vigas continuas |

<br>

### 🏛️ `guiaej.py` — Índice de enunciados de ejercicios y función que los resuelve

Script interactivo de consulta en la calculadora (y tabla de referencia a continuación) que lista todos los ejercicios de **Segura Franco (7a Ed., Cap. 3 y 4)** y **Nilson, Darwin & Dolan (15th Ed., Cap. 5 y 6)** junto con el script y función exacta que los resuelve:

| Libro | Ejercicio | Enunciado resumido | Script y función que lo soluciona |
|-------|-----------|--------------------|-----------------------------------|
| **Segura** | **Prob. 3.1a** | Viga `0.30×0.50 m` (`d=0.41 m`), `L=8 m`, `c=0.25 m`, `w=21.44 kN/m`, `U=1.8`, `f'c=21.1 MPa`, `fy=240 MPa`: diseñar estribos verticales `#2, #3, #4` y zonas `S` y `S_tot`. | `cortint.py` → Op. 1: `viga_zonas_dobl()` (y `cortbas.py` → Op. 2) |
| **Segura** | **Prob. 3.1b** | Misma viga Prob. 3.1: absorber el exceso de cortante únicamente con barras longitudinales dobladas a 45° (`Avt`). | `cortint.py` → Op. 1: `viga_zonas_dobl()` |
| **Segura** | **Prob. 3.1c** | Misma viga Prob. 3.1: combinar estribos `#2 @ 0.14 m` con barras dobladas a 45° para resistir el cortante restante. | `cortint.py` → Op. 1: `viga_zonas_dobl()` (`s_est = 140 mm`) |
| **Segura** | **Prob. 3.2** | Misma viga Prob. 3.1 (`As=4863 mm²`, `ρw=0.03954`): calcular `φVc` con la ecuación detallada (`Vud/Mu`) cada `0.50 m`. | `cortint.py` → Op. 2: `vc_detallado_viga()` (`dx = 0.5 m`) |
| **Segura** | **Prob. 3.3** | Viga `0.35×0.35 m` (`d=0.28 m`), `L=3.35 m`, `col=0.35 m` con losa en voladizo: `Vu(d)=32.42 kN`, `Tu(d)=14.37 kN·m`. Diseño por cortante y torsión. | `cortint.py` → Op. 4 (Sub. 2): `friccion_torsion_mcft()` |
| **Segura** | **Prob. 4.1a** | Viga continua de 2 luces (`6.70 m`, `7.70 m`) y voladizo (`1.85 m`), `0.60×0.45 m` (`d=0.38 m`): puntos de corte, extensión tras PI y `ld` con `Ktr`. | `ldint.py` → Op. 4: `viga_continua_ld()` + `ldbas.py` → Op. 1: `ld_traccion()` |
| **Segura** | **Prob. 4.1b** | Misma viga Prob. 4.1: verificar diámetro máximo de barras positivas `#5` en los puntos de inflexión (`ld ≤ Mn/Vu + la`). | `ldint.py` → Op. 2: `chequeo_inflex_apoyo()` |
| **Nilson** | **Ex. 5.5** | Viga con `Vu=76 kips`, `Mu=115 ft-kips`, `b=14 in`, `d=22 in`, `As=4.0 in²`: hallar espaciamiento de estribos `s` por el método MCFT. | `cortint.py` → Op. 4 (Sub. 3): `friccion_torsion_mcft()` |
| **Nilson** | **Ex. 5.6** | Ménsula/apoyo con `Vu=100 kips`, `Nu=20 kips`, fisura a 20° u horizontal: diseño de acero `Avf` por cortante-fricción. | `cortint.py` → Op. 4 (Sub. 1): `friccion_torsion_mcft()` |
| **Nilson** | **Probs. 5.1–5.5** | Viga `b=12 in`, `d=22 in`, `f'c=4000 psi`, `fyt=60000 psi`, estribos `#4` a varios `s` (`8, 12, 24, 6 in`) o sin estribos: hallar capacidad `φVn`. | `cortbas.py` → Op. 1: `cap_seccion()` |
| **Nilson** | **Probs. 5.6–5.7** | Viga `b=15 in`, `d=32 in` (o `16×22 in`), estribos `#3`/`#4`, varios `Vu` (`40, 90, 150, 350 kips`): hallar espaciamiento requerido `s`. | `cortbas.py` → Op. 2: `esp_estribos()` |
| **Nilson** | **Prob. 5.8** | Viga simple `L=22 ft`, `bw=12 in`, `d=24 in`, `f'c=4000 psi`, estribos `#3 @ 12 in`: hallar carga uniforme mayorada máxima `wu` por cortante. | `cortbas.py` → Op. 3: `carga_max_viga()` |
| **Nilson** | **Prob. 5.9** | Seleccionar `bw` y `d = 2 bw` para `Vu = 25, 50, 100 kips` con: a) sin estribos, b) `Av_min`, c) `Vs = 2 Vc`. | `cortbas.py` → Op. 4: `dim_seccion()` |
| **Nilson** | **Probs. 5.10–5.11** | Viga `10×20 in` (`d=17.5 in`), `ln=15 ft`, `3#9`, `D=1.27, L=3.70 kips/ft`: diseñar estribos `#3` con ecuación simplificada (5.10) y detallada (5.11). | `cortint.py` → Op. 1: `viga_zonas_dobl()` (5.10) y Op. 2: `vc_detallado_viga()` (5.11) |
| **Nilson** | **Prob. 5.12** | Viga T `bw=14 in`, `d=31 in`, `ln=24 ft`, `6#10`, `D=2.67, L=5.36 kips/ft`, `f'c=5000 psi`: diseñar estribos `#4` y zonas. | `cortint.py` → Op. 1: `viga_zonas_dobl()` |
| **Nilson** | **Probs. 5.13–5.16** | Viga `11×16 in`, `L=18 ft`, `wu=5.3 kips/ft`, carga central `Pu=12 kips` y momentos en apoyos `ML, MR`: diseñar estribos `#3` con `Vc` simp. y det. | `cortint.py` → Op. 2: `vc_detallado_viga()` |
| **Nilson** | **Probs. 5.17–5.18** | Viga de Prob. 5.10 (`10×20 in`) con compresión axial `Nu = +88 kips` (5.17) o tracción axial `Nu = -44 kips` (5.18). | `cortint.py` → Op. 3: `cortante_axial()` |
| **Nilson** | **Probs. 5.19–5.20** | Rediseño a cortante de las vigas 5.10 y 5.12 aplicando la Teoría del Campo de Compresión Modificado (MCFT). | `cortint.py` → Op. 4 (Sub. 3): `friccion_torsion_mcft()` |
| **Nilson** | **Probs. 5.21–5.22** | Apoyo/ménsula prefabricada con `Vu=85 kips`, `Nu=17 kips`, placa inclinada o barras anguladas: diseño por cortante-fricción. | `cortint.py` → Op. 4 (Sub. 1): `friccion_torsion_mcft()` |
| **Nilson** | **Ex. 6.1** | Barras superiores `#9` con epóxico e inferiores `#8` sin epóxico, concreto liviano, estribos `#4@5 in`: hallar `ld` simplificada y general. | `ldbas.py` → Op. 1: `ld_traccion()` |
| **Nilson** | **Ex. 6.2–6.3** | Anclaje de barras `#9` superiores en columna de `15 in` usando gancho estándar (`ldh`) o barra con cabeza (`ldt`). | `ldbas.py` → Op. 2: `ldh_gancho_cabeza()` |
| **Nilson** | **Ex. 6.4** | Viga simple con `5#10`, corte de `2#10`, verificación de `ld`, chequeo en apoyo y diseño de estribos adicionales (*binder stirrups*). | `ldint.py` → Op. 1: `corte_barras_viga()` y Op. 2: `chequeo_inflex_apoyo()` |
| **Nilson** | **Ex. 6.5** | Empalme por traslapo a compresión de barras `#11` con `#10` en columna confinada con estribos (`lsc` vs `ldc`). | `ldbas.py` → Op. 4 (Sub. 2): `empalmes_traslapo()` |
| **Nilson** | **Probs. 6.1–6.6** | Calcular `ld` en tracción para barras `#6, #7, #8, #9` variando recubrimiento, separación, epóxico, estribos y `As_req/As_prov`. | `ldbas.py` → Op. 1: `ld_traccion()` |
| **Nilson** | **Probs. 6.7–6.8** | Re-evaluar Probs. 6.5 y 6.6 empleando ganchos estándar de 90°/180° (`ldh`) y barras con cabeza (`ldt`). | `ldbas.py` → Op. 2: `ldh_gancho_cabeza()` |
| **Nilson** | **Prob. 6.9** | Viga en voladizo `L=96 in`, `b=11 in`, `d=21 in` con `2#11` anclada en columna de `20×18 in`: verificar `ld` en voladizo y en columna (recta y con gancho). | `ldint.py` → Op. 3: `voladizo_columna()` |
| **Nilson** | **Prob. 6.10** | Viga simple `L=28 ft`, `wu=6.5 kips/ft`, `b=14 in`, `d=23 in`, `4#10` (cortar `2#10`): punto de corte, chequeo en apoyo y estribos adicionales (*binder*). | `ldint.py` → Op. 1: `corte_barras_viga()` y Op. 2: `chequeo_inflex_apoyo()` |
| **Nilson** | **Prob. 6.11** | Columna con `8#10` arriba empalmadas con `8#11` abajo (`f'c=4000 psi`, `fy=60000 psi`): longitud de traslapo con estribos y con espiral. | `ldbas.py` → Op. 4 (Sub. 2): `empalmes_traslapo()` |

<br>

### 🚰 `redsan.py` — Diseño de Red Sanitaria: Caudales, Ramales, Fuerza Tractiva y Cajas (NTC 1500)

Desarrolla paso a paso los **Pasos 1, 2 y 5** de diseño de redes de aguas residuales en edificaciones:

| Opción | Función | Qué resuelve paso a paso |
|--------|---------|--------------------------|
| `1. Paso 1: Caudal Residual (Q)` | `caudal_sanitario()` | Calcula el caudal máximo probable por Unidades de Descarga (`Q = 0.1163·UD^0.6875` y `Q = 0.074·UD^0.7501` en `L/s`) o por Factor de Simultaneidad (`Fs = 1/√(n-1)`, `Qd = Σq·Fs·K2`) |
| `2. Paso 2: Ramales y Fuerza Tr` | `ramal_colector()` | **2.1)** Diámetro teórico por Manning invertido `Ø = 1.55·(Q·n/So^0.5)^(3/8)` con criterio de inodoro WC (`Ø ≥ 4" / 107 mm`). **2.2)** Parámetros a tubo lleno (`Vo, Ao, Qo, RHo`). **2.3)** Relaciones reales (`yw/Ø, RHr/RHo, VR/Vo`) a partir de `Q/Qo`, chequeo de ocupación `yw/Ø ≤ 0.75` y autolimpieza por **Fuerza Tractiva** `τo = 1000·RHr·So ≥ 0.15 kgf/m²` (o `0.12 kgf/m²`) |
| `3. Paso 5: Cajas, Pozos y Cotas` | `cotas_cajas()` | Calcula Cota Clave de salida (`CC_sal = CC_ent - L·So`), Cota Batea (`CB = CC - Ø`), profundidad `h = CR - CB`, clasifica entre **Caja de Inspección** (`h ≤ 1.50 m`) y **Pozo de Inspección** (`h > 1.50 m, Ø ≥ 1.20 m`) y entrega cotas de empalme (`Batea → Clave` y `Batea → Batea`) |

<br>

### 🚰 `bajvent.py` — Bajantes Sanitarias, Sistema de Ventilación y Bajantes de Aguas Lluvias

Desarrolla paso a paso los **Pasos 3 y 4** de la guía sanitaria y el **Punto 1.4** del Parcial Final:

| Opción | Función | Qué resuelve paso a paso |
|--------|---------|--------------------------|
| `1. Paso 3: Bajante Sanitaria` | `diseno_bajante()` | Con relación de corona `r = 7/24` (`0.2917`) o `r = 1/3` (`0.3333`), calcula `Q_bar = 1.737·r^(5/3)·Ø_bar^(8/3)`, diámetro requerido `Ø_bar` en pulgadas, áreas `AT, Ac, Aa`, **Velocidad Terminal** `Vt = 2.76·(Q_bar/Ø_bar)^(2/5)` y **Longitud Terminal** `LT = 0.10·Vt²` y `10·Ø_bar` |
| `2. Paso 4: Ventilacion y Aire` | `ventilacion_aire()` | Calcula el caudal de aire arrastrado `Q_aire = Vt·r_aire·AT`, la **Longitud Equivalente Máxima Admisible** `Le = 2.66·Ø_ven^5 / (f·Q_aire²)` (con `f = 0.026`), el diámetro mínimo de ventilación `Ø_ven` para una longitud dada y la pérdida `hF_aire = 7.815·f·L·Q_aire² / Ø_ven^5` |
| `3. Punto 1.4: Bajante Lluvias` | `bajante_lluvias()` | Calcula el **Área Máxima de Drenaje `A_max`** para una bajante de lluvias (p. ej. `3"` con `I = 5.87 pulg/hr`, `r = 7/24`, `C = 0.90` → `Q_bar = 4.142 L/s`, `i = 0.041416 L/(s·m²)`, `A_max = 111.12 m²`) o el diámetro de bajante para un área dada |

<br>

### 🚰 `aguapot.py` — Redes de Agua Potable y Guía Teórica del Parcial Final

Combina el cálculo hidráulico de tramos a presión con la guía descriptiva del componente teórico del parcial:

| Opción | Función | Qué resuelve paso a paso |
|--------|---------|--------------------------|
| `1. Calcular Tramo Agua Potable` | `tramo_agua_pot()` | Continuidad (`Q = V·A`, chequeo `0.60 ≤ V ≤ 2.50 m/s`), pérdida por fricción `hf` (**Hazen-Williams** para `Ø ≥ 2"`, **Flamant** para `Ø < 2"` y **Darcy-Weisbach**), pérdidas menores por accesorios `hl = ΣK·V²/(2g)` y **Ecuación de Bernoulli** (con chequeo de `P_min` y `P_max = 50 m.c.a. / 71 PSI` para VRP) |
| `2. Guia Teorica Parcial (1.1-4)` | `teoria_parcial()` | Guía meramente descriptiva para responder el componente teórico: **1.1)** Ecuaciones y parámetros mínimos de agua potable, **1.2)** Casos de instalación de Válvulas Reguladoras de Presión (VRP), **1.3)** Relaciones `rw = 7/24`, `r_aire = 17/24` y Longitud Terminal `LT`, **4)** Resumen de los Pasos 1 a 5 |

<br>

### 🚰 `parcial.py` — Componente Práctico Completo del Parcial Final e Índice de Funciones

Integra en un solo script el flujo completo de los 3 puntos prácticos del Parcial Final (`2.1`, `2.2` y `2.3`) y un índice interactivo de qué función resuelve cada tema:

| Opción | Función | Qué resuelve paso a paso |
|--------|---------|--------------------------|
| `1. Practico 2.1: Red Sanitaria` | `prac_21_sanitaria()` | **Paso 1:** Caudal por simultaneidad `Fs = 1/√(n-1)`. **Paso 2:** Ramal horizontal por Manning invertido y criterio WC (`Ø ≥ 4" / 107 mm`). **Paso 3:** Verificación de `yw/Ø ≤ 0.75` y fuerza tractiva `τo ≥ 0.12 kgf/m²`. **Paso 4:** Bajante sanitaria de 4 pisos (`Ø_bar = 4"`, `Vt` y `LT`) |
| `2. Practico 2.2: Ventilacion` | `prac_22_ventilacion()` | **Paso 1:** Caudal de aire arrastrado `Q_aire = Vt·r_aire·AT`. **Paso 2:** Dimensionamiento de columna de ventilación `Le = 2.66·Ø_ven^5 / (f·Q_aire²)` y criterio de conexión cada 3 pisos con tubos de alivio en Y |
| `3. Practico 2.3: Aguas Lluvias` | `prac_23_lluvias()` | **Paso 1:** Caudal de cubierta `Q_lluvias = C·i·A_cubierta`. **Paso 2:** Distribución en `N` bajantes `Ø_BAL = [Q_sector/(1.737·r^(5/3))]^(3/8)`. **Paso 3:** Diseño del colector horizontal de salida a Caja de Inspección (`60×60 cm²`, `So = 1%–2%`, fuerza tractiva `τo ≥ 0.12 kgf/m²` y empalme Batea a Clave) |
| `4. Indice de Temas y Funciones` | `indice_ejercicios_inst()` | Lista todos los pasos de clase y puntos del parcial (`Paso 1` a `Paso 5`, `Par 1.1` a `Par 2.3`) indicando el script y función exacta que los resuelve |

<br>

### 🚰 `parsan.py` — Script dedicado al Parcial del Cuaderno (`WhatsApp.pdf`, Págs. 1 a 20)

Sigue exactamente el orden, redondeos, tablas internas de PVC (Pág. 5) y tabla de relaciones hidráulicas (Pág. 2) del cuaderno de clase `WhatsApp.pdf`:

| Opción | Función | Páginas del PDF y qué resuelve paso a paso |
|--------|---------|--------------------------------------------|
| `1. Ramal Apto Tipo (Pag 1-6)` | `tramo_apto()` | **Págs. 1 a 6:** Calcula `Q = 0.1163·UD^0.6875` redondeado a 2 decimales (`1 UD → 0.12`, `2 UD → 0.19`, `3 UD → 0.25`, `5 UD → 0.35 L/s`), diámetro por Manning invertido, asigna `Ø_int` de la Tabla PVC Pág. 5 (`1½"=0.04268 m`, `2"=0.05449 m`, `3"=0.07619 m`, `4"=0.10770 m`), busca en la **Tabla Pág. 2** (`V/Vo, d/D, R/Ro, H/D`), evalúa `yn` con la ecuación de la Pág. 1 (`0.85845·(Q/Qo)^0.58968`) y verifica `τo ≥ 0.15 kgf/m²` (si no cumple con `1%`, recalcula automáticamente con `2%` dando `τo = 0.1696 kgf/m²`) |
| `2. Bajantes BAR 1..5 (Pag 6-11)` | `bajantes_edificio()` | **Págs. 6 a 11:** Resta el 1er piso (`N - 1` pisos conectados → `UDT = UD_piso · (N - 1)`), calcula `Q`, evalúa `Ø_BAR = [Qd / (1.74·r^(5/3))]^(3/8)` con `r = 7/24, 1/3 o 1/4`, aplica criterio WC (`4"`) o sin WC (`2", 3"`), y calcula `Vt = 2.762·(Q/Ø)^(2/5)` y `Lt = 0.17·Vt²` (*"Usar esta en el parcial"*, Pág. 8) y `10·Ø_BAR` (`1.016 m`) |
| `3. Ventilacion+Moody(Pag 12-13)` | `ventilacion_moody()` | **Págs. 12 y 13:** Calcula `Q_aire = Vt·(17/24)·A_bajante`, el diámetro de ventilación `Ø_vent = [Q_aire/(1.74·(17/24)^(5/3))]^(3/8)` (`2.66" → 3"`), el **Número de Reynolds del aire** `NR = Vt·Ø_vent / 1.6×10⁻⁵` (`11453.55`), la rugosidad relativa `ε = 0.0015 / Ø_mm` (`1.89×10⁻⁵ → f = 0.029`) y la longitud máxima `Le = 2.66·Ø_ven^5 / (f·Q_aire²)` |
| `4. Red 1er Piso/Caja(Pag 14-19)` | `colectores_cajas()` | **Págs. 14 a 19:** **Sub 1:** Tramos colectores del 1er piso y entre cajas (`91 → 169 → 286 → 312 → 624 → 936 UD`) cambiando automáticamente a `Q = 0.074·UD^0.7504` cuando `UD > 240`, y calcula `Ø`, `Vo`, `Qo` y `Qd/Qo` con `Ø_nom = 0.1016 m` (`Vo = 0.96 m/s, Qo = 7.78 L/s`). **Sub 2:** Altura de agua en Caja de Inspección por tiempo de retención `tR = 20 s` (`V = Q·tR = 110 L`, `hw = V/AT = 0.30 m`) y altura total con borde libre `BL = 0.30 m` (`H = 0.60 m`) |
| `5. Aguas Lluvias (Pag 19-20)` | `lluvias_cuaderno()` | **Págs. 19 y 20:** Dado `A` (`50 m²`), `i` (`120 mm/hr`) y `C` (`0.95`), calcula `Q_ALL = C·(i/3600)·A = 1.58 L/s` y `Ø_BALL = [Q_ALL / (1.74·(7/24)^(5/3))]^(3/8) = 2.00"` |

---

## 💡 Cómo añadir un script nuevo

1. 📁 Colócalo en la carpeta del tema (crea la carpeta si no existe) con un nombre de **máximo 8 caracteres** antes de `.py`, **menos de 300 líneas** y **100% ASCII**.
2. 📚 Añade una fila en la tabla de [Catálogo de scripts](#-catálogo-de-scripts) y actualiza el contador del badge superior.
3. 🌊 Escribe su apartado en [Descripción de scripts](#-descripción-de-scripts) indicando qué problema resuelve, qué datos pide y qué pasos muestra.
4. 📐 Repasa los [requisitos](#-requisitos-y-notas-de-uso) antes de pasarlo a la calculadora.

# Registro de Cambios (Changelog)

Todas las modificaciones notables de este proyecto se documentan en este archivo.

El formato se basa en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/),
y este proyecto se adhiere a [Semantic Versioning](https://semver.org/lang/es/).

> **Zona horaria de referencia:** Ciudad de México (CST / UTC-6).

## [1.30.1] - 2026-12-08

### Seguridad

- **Actualización Crítica de Next.js y Dependencias Transitivas (`web/`, `crm/`, `checador/`)**:
  - **`web/`**: actualización de Next.js a `16.5.1` (`eslint-config-next` `16.4.6`), `sharp` a `0.35.6`, `nanoid` a `3.3.20`, y `overrides` para `postcss >= 8.5.18` (`8.5.34`) y `source-map-js >= 1.2.2` (`1.3.0`) en [`web/package.json`](file:///Users/laclavees12345/code/iqissmexico/main/web/package.json) y [`web/package-lock.json`](file:///Users/laclavees12345/code/iqissmexico/main/web/package-lock.json).
  - **`crm/`**: actualización de Next.js a `15.5.29` (`@next/eslint-plugin-next` y `eslint-config-next` `15.5.29`), y `overrides` en [`crm/pnpm-workspace.yaml`](file:///Users/laclavees12345/code/iqissmexico/main/crm/pnpm-workspace.yaml) para `sharp` (`0.35.6`), `postcss` (`8.5.34`), `nanoid@^3.0.0 >= 3.3.18` y `source-map-js` (`1.3.0`) reflejados en [`crm/package.json`](file:///Users/laclavees12345/code/iqissmexico/main/crm/package.json) y [`crm/pnpm-lock.yaml`](file:///Users/laclavees12345/code/iqissmexico/main/crm/pnpm-lock.yaml).
  - **`checador/`**: alineación de `next` (`16.4.6`) y `eslint-config-next` (`16.4.6`) en [`checador/package.json`](file:///Users/laclavees12345/code/iqissmexico/main/checador/package.json) manteniendo `sharp 0.35.5`, `postcss 8.5.32`, `nanoid 3.3.20` y `source-map-js 1.2.2`.
- **Endurecimiento de Imágenes Docker de Producción (`runner`)**:
  - En [`web/Dockerfile`](file:///Users/laclavees12345/code/iqissmexico/main/web/Dockerfile), [`crm/Dockerfile`](file:///Users/laclavees12345/code/iqissmexico/main/crm/Dockerfile) y [`checador/Dockerfile`](file:///Users/laclavees12345/code/iqissmexico/main/checador/Dockerfile), agregado `apk upgrade --no-cache` (parcheo de `zlib`, `libssl3`, `libcrypto3`, `busybox`) y remoción de `npm`, `npx`, `corepack`, `yarn` y `yarnpkg` del runtime final para eliminar CVEs de herramientas CLI (`tar`, `cross-spawn`, `brace-expansion`, `pacote`, `sigstore`, `ip-address`, `picomatch`).

### Mejorado

- **Dockerfiles Autónomos sin Imágenes Base Externas de Node**:
  - Reemplazo de `drvita1982/iqmx-frontend-base:latest`, `drvita1982/iqmx-crm-base:latest` y `drvita1982/iqmx-checador-base:latest` por stage autónomo `node:22-alpine AS deps` con caché BuildKit (`npm ci` / `pnpm install --frozen-lockfile`), conservando compatibilidad con `target: deps` en [`docker-compose.yml`](file:///Users/laclavees12345/code/iqissmexico/main/docker-compose.yml) y eliminando el `npm install` incremental en la etapa `builder` de [`checador/Dockerfile`](file:///Users/laclavees12345/code/iqissmexico/main/checador/Dockerfile).

## [1.30.0] - 2026-11-26

### Añadido

- **Número de Empleado Dedicado para Quiosco Físico (`checador/`)**:
  - Nuevo campo `numero_empleado` (`varchar(8)`, opcional y gestionado por el administrador) e índice único parcial `uq_empleados_org_numero_empleado` en [`schema.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/lib/db/schema.ts) con migración Drizzle [`0009_damp_mongoose.sql`](file:///Users/laclavees12345/code/iqissmexico/main/checador/drizzle/0009_damp_mongoose.sql).
  - Conservación íntegra de `codigo_interno` para el número de nómina alfanumérico sin alterar integraciones con sistemas externos de nómina ni reportes de asistencia.
  - Validación en [`admin.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/actions/admin.ts) y [`employees.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/services/admin/employees.ts) para aceptar exclusivamente dígitos numéricos (máximo 8 caracteres), con manejo explícito de errores de unicidad.
  - En [`EmployeesClient.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/admin/EmployeesClient.tsx), separación clara entre el campo "Núm. de empleado" (con tooltip interactivo explicando que identifica al colaborador en el quiosco físico para consultar su semana) y "Núm. de nómina (opcional)", visualizando ambos identificadores en el directorio.
  - Búsqueda en [`/api/sync/acknowledgment`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/api/sync/acknowledgment/route.ts) ligada exclusivamente al número de empleado numérico, garantizando que solo los colaboradores con número habilitado por el administrador puedan consultar su semana.

### Mejorado

- **Ventana Estricta del Acuse Semanal (`checador/`)**:
  - Función pura `isAcknowledgmentWindowOpen` en [`weekly-acknowledgment.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/services/reports/weekly-acknowledgment.ts): en días previos al cierre del periodo (ej. lunes a jueves), el colaborador puede consultar de manera informativa su progreso de horas ordinarias y extras, pero los botones de "Aceptar de conformidad" y "Rechazar / Discrepancia" permanecen inhabilitados.
  - La confirmación y registro del acuse (tanto en backend como en frontend) se habilita únicamente durante el último día laboral del colaborador en el periodo.
  - En [`KioskApp.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/kiosk/KioskApp.tsx), teclado numérico táctil adaptado a 8 dígitos para "Número de empleado" y aviso informativo cuando la consulta se realiza en días previos al cierre.
- **Actualización Comercial y Reforma 2027 (`web/`)**:
  - Landing comercial [`/landingpage/checador`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/landingpage/checador/page.tsx): actualización completa de beneficios, textos y mockup del panel para reflejar el soporte a jornadas Diurna (46h), Mixta y Nocturna, horas extras dobles (200%) y triples (300%), PDF Oficial STPS con sellado SHA-256, Acuse Semanal táctil y Dispositivo Personal Móvil 1:1 con GPS puntual.
  - Guía interactiva [`/guia-jornada-2027`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/guia-jornada-2027/page.tsx) y script [`build-guia-2027-pdf.mjs`](file:///Users/laclavees12345/code/iqissmexico/main/web/scripts/build-guia-2027-pdf.mjs): corte actualizado al 26 de noviembre de 2026, mención a los Arts. 60, 61 y 66–68 de la LFT, y regeneración del documento descargable [`reforma-laboral-2027-checador-facial.pdf`](file:///Users/laclavees12345/code/iqissmexico/main/web/public/downloads/reforma-laboral-2027-checador-facial.pdf).
  - Actualización de los diagramas vectoriales [`papel-vs-registro-electronico.svg`](file:///Users/laclavees12345/code/iqissmexico/main/web/public/images/checador/deck/papel-vs-registro-electronico.svg) y [`soluciones-a-la-medida.svg`](file:///Users/laclavees12345/code/iqissmexico/main/web/public/images/checador/deck/soluciones-a-la-medida.svg) destacando reportes oficiales STPS y geocercas avanzadas.

### Corregido

- **Persistencia de Vectores Faciales al Editar Colaborador (`checador/`)**:
  - Corrección en [`updateEmployeeWithVectors`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/services/admin/employees.ts) que forzaba erróneamente la captura de al menos una fotografía al actualizar un colaborador; ahora se conservan intactos los vectores biométricos existentes cuando no se proporcionan nuevas capturas.

---

## [1.29.0] - 2026-11-26

### Añadido

- **Sprint A — Cumplimiento Normativo LFT 2027 y Reportes Oficiales STPS (`checador/`)**:
  - **Desglose de Horas Extras LFT (Arts. 66–68)**: Motor determinista en [`attendance-compliance.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/services/reports/attendance-compliance.ts) que acumula horas por semana natural, clasificando las primeras 9 horas extras como dobles (200%) y los excedentes como triples (300%).
  - **Soporte para Tipos de Jornadas (Arts. 60 y 61 LFT)**: Selector en turnos de `/horarios` (`diurna`, `mixta`, `nocturna`) con soporte de cruce de medianoche y límites configurables por organización en `/configuracion` (defaults legales 48h, 45h y 42h). Migraciones Drizzle [`0005_mighty_redwing.sql`](file:///Users/laclavees12345/code/iqissmexico/main/checador/drizzle/0005_mighty_redwing.sql) y [`0006_tiresome_wind_dancer.sql`](file:///Users/laclavees12345/code/iqissmexico/main/checador/drizzle/0006_tiresome_wind_dancer.sql).
  - **Sellado Criptográfico SHA-256 de Asistencias**: Generación del hash inmutable `sello_integridad_sha256` en [`integrity-seal.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/lib/security/integrity-seal.ts) al registrar nuevas checadas en [`/api/sync/attendance`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/api/sync/attendance/route.ts). Migración Drizzle [`0007_illegal_blacklash.sql`](file:///Users/laclavees12345/code/iqissmexico/main/checador/drizzle/0007_illegal_blacklash.sql).
  - **Generador de Reporte Oficial PDF STPS**: Servicio [`stps-pdf.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/services/reports/stps-pdf.ts) (`pdf-lib`) integrado en el modal de exportación de `/dashboard` y [`/api/admin/reports/attendance`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/api/admin/reports/attendance/route.ts) con Razón Social, RFC, Registro Patronal IMSS, desglose de horas ordinarias/dobles/triples, bitácora cronológica con sellos SHA-256 abreviados y hash del documento.
  - **Modal de Reportes con Temporalidad Flexible**: Selector interactivo de periodos (`semanal`, `catorcenal`, `quincenal`, `mensual`, `personalizado`) con checkboxes para Resumen de Prenómina y Detalle GPS, más columna `Alerta Jornada` (`1`/`0`) en CSV.
  - **Separación de Límites de Membresía SaaS**: Kioscos físicos validados contra `maxDispositivos` y dispositivos móviles personales contra `maxEmpleados` activos. Revocación automática del dispositivo móvil e invalidación en Redis al dar de baja al colaborador.
- **Sprint B — Acuse Semanal de Asistencia y Recuperación Web (`checador/`)**:
  - **Acuse de Conformidad de Asistencia (Arts. 784 y 804 Fracc. III LFT)**:
    - Campo `acuse_semanal_enabled` (deshabilitado por defecto) en `organizaciones` y tabla `acuses_semanales` en [`schema.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/lib/db/schema.ts) con migración Drizzle [`0008_equal_terrax.sql`](file:///Users/laclavees12345/code/iqissmexico/main/checador/drizzle/0008_equal_terrax.sql).
    - Servicio [`weekly-acknowledgment.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/services/reports/weekly-acknowledgment.ts) y endpoints [`/api/sync/acknowledgment`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/api/sync/acknowledgment/route.ts) (`GET`/`POST`) con sellado criptográfico SHA-256 (`computeAcknowledgmentIntegrityHash`).
    - Flujo táctil en quiosco PWA [`KioskApp.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/kiosk/KioskApp.tsx) sin asumir teclado físico: botón **Mi Semana** en cabecera con teclado numérico en pantalla (número de nómina), auto-disparo de acuse al registrar `salida` en el último día laboral del turno (con auto-cierre de 12 s para no demorar filas) y botones táctiles gigantes `Aceptar de conformidad` y `Rechazar / Discrepancia` sin captura de texto.
    - Banner de alertas de discrepancias y conciliación administrativa (`resolveAcknowledgmentAction`) en [`/dashboard`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/admin/DashboardAttendanceClient.tsx) para `ORG_ADMIN` y `RH_ASSISTANT`.
  - **Recuperación de Contraseña Web en `/login`**:
    - Servicio [`password-reset.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/services/auth/password-reset.ts) con tokens efímeros de 15 minutos en Redis y envío mediante [`mailer.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/lib/mail/mailer.ts) (Mailtrap con fallback seguro en consola).
    - Enlace "¿Olvidaste tu contraseña?" en [`LoginClient.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/auth/LoginClient.tsx), endpoints [`/api/auth/forgot-password`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/api/auth/forgot-password/route.ts) y [`/api/auth/reset-password`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/api/auth/reset-password/route.ts), y pantalla [`/reset-password`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/(auth)/reset-password/page.tsx).

### Mejorado

- **Claridad Legal y Argumentación en Configuración (`checador/`)**:
  - Incorporación de textos explicativos y fundamentación legal en todas las tarjetas de [`ConfiguracionClient.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/admin/ConfiguracionClient.tsx): Art. 132 Fracc. XXXIV y Art. 804 LFT (reportes y datos patronales STPS), Arts. 60, 61 y 69 LFT (topes de jornada diurna, mixta y nocturna), Arts. 784 y 804 Fracc. III LFT (acuse de conformidad) y normatividad LFPDPPP (PIN de auditoría y evidencias locales).

---

## [1.28.0] - 2026-11-25

### Añadido

- **Dispositivo Móvil Personal 1:1 y Registro GPS No Bloqueante (`checador/`) [Sprint 1 - P0]**:
  - Soporte de dispositivos móviles asignados a colaboradores específicos (`tipo = "movil_personal"`, `empleadoId NOT NULL`, `sucursalId = NULL`) en [`checador/src/lib/db/schema.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/lib/db/schema.ts).
  - Migración Drizzle [`0003_lazy_charles_xavier.sql`](file:///Users/laclavees12345/code/iqissmexico/main/checador/drizzle/0003_lazy_charles_xavier.sql) y [`0004_sad_mentallo.sql`](file:///Users/laclavees12345/code/iqissmexico/main/checador/drizzle/0004_sad_mentallo.sql).
  - Captura de geolocalización GPS puntual no bloqueante en el quiosco móvil (`latitud`, `longitud`, `precisionGps`, `isMockLocation`) sin rastreo continuo de fondo ni vulneración de batería/privacidad.
  - Minimización de datos biométricos conforme a LFPDPPP: el dispositivo móvil personal únicamente sincroniza y retiene los vectores biométricos del colaborador asignado.
  - Aviso de privacidad biométrica y confirmación obligatoria en el primer ingreso al quiosco en dispositivos móviles personales.
  - Alta rápida en `/dispositivos`: al seleccionar un colaborador, el nombre se autogenera (`dispositivo_[nombre]_[4_digitos]`) y se omite la selección obligatoria de sucursal.
- **Resolución de Incidencias Operativas y Auditoría en RH (`checador/`) [Sprint 2 - P1]**:
  - Clasificación automática de registros GPS fuera de radio o imprecisos como incidencias no bloqueantes en [`checador/src/services/sync/gps-incidence.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/services/sync/gps-incidence.ts).
  - Gestión y justificación de incidencias en [`checador/src/services/admin/incidents.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/services/admin/incidents.ts) con registro inmutable en `audit_logs` y motivo obligatorio de resolución.
  - Enlaces directos a Google Maps para verificación de coordenadas geográficas en el tablero de incidencias.
- **Respaldo Documental Opcional por Colaborador (`checador/`)**:
  - Nueva tabla `empleadoDocumentos` y servicio en [`checador/src/services/admin/employee-documents.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/services/admin/employee-documents.ts) para adjuntar documentos del colaborador (PDF, JPG, PNG ≤ 5 MB) sin bloquear el alta.
- **Soporte de Imágenes HEIC/HEIF de iPhone y Carga Múltiple (`checador/`)**:
  - Integración de biblioteca de decodificación y normalización de imágenes HEIC a canvas/JPEG vía [`heic-to`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/lib/pwa-ml/image-loader.ts).
  - Selección simultánea de hasta 3 fotos de rostro en un solo paso con barra de progreso interactiva en tiempo real y reporte descriptivo de errores.

### Cambiado

- **Experiencia del Quiosco para Dispositivos Personales (`checador/`)**:
  - Eliminación de la solicitud de PIN de administrador en dispositivos de tipo móvil personal; el colaborador cuenta con acceso directo a su historial de checadas (`History`) y opción de desvincular el dispositivo de manera autónoma.
- **Reportes de Asistencia Unificados (`checador/`)**:
  - Unificación de botones en la cabecera del tablero: un solo botón de "Exportar CSV" que entrega en un único archivo tanto el resumen semanal como el detalle cronológico completo con coordenadas GPS y enlace cartográfico.
- **Separación de Filtros en Monitoreo (`checador/`)**:
  - Filtro estricto e independiente entre "Rechazados" (rechazos biométricos / spoofing) e "Incidencias" (asistencias válidas con anomalía de ubicación GPS o turno).
- **Indicador de Enrolamiento Facial en Directorio (`checador/`)**:
  - Reemplazo del ícono de reloj por el ícono de escaneo facial (`ScanFace`) en la columna Rostros de `/empleados`, mostrando con precisión el número exacto de fotos procesadas (1, 2 o 3).

### Corregido

- **Conteo de Vectores Biométricos por Colaborador (`checador/`)**:
  - Corrección en [`listEmployees`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/services/admin/employees.ts) que arrojaba `0` rostros debido a la ejecución de subconsultas correlacionadas en PostgreSQL; ahora se utiliza agregación `groupBy` con `Promise.all` y mapeo en memoria.
- **Manejo de Errores Silenciosos en Enrolamiento Facial (`checador/`)**:
  - Detección y despliegue amigable en pantalla de fallos al cargar o procesar imágenes corruptas o no soportadas en el cliente.

---

## [1.27.1] - 2026-11-25

### Añadido

- **Registro Manual de Clientes Físicos y Vinculación Sin Duplicados (`api/` & `web/`) [SPEC-007]**:
  - **Diseño UI en Google Stitch**:
    - Generación de la pantalla de catálogo y modal de alta manual [`39e3be1ab94242fe9eb3ea7cb181268f`](file:///Users/laclavees12345/code/iqissmexico/main/02-docs/servicios/web.md) dentro del proyecto `7336256985322964978` (`IQMX Admin - Foro Colaborativo y Bots MCP`) aplicando el Design System oficial `assets/3acb582a627642a1bb987e143aea7bc4` (*IQISSMexico Enterprise Console*).
  - **Persistencia, Migración y Modelos (`api/`)**:
    - Migración Alembic [`a7b8c9d0e1f2_manual_customers_nullable_pw_and_phone_norm.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/alembic/versions/a7b8c9d0e1f2_manual_customers_nullable_pw_and_phone_norm.py) para permitir `password_hash = Column(String(255), nullable=True)` en [`api/app/models/user.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/models/user.py) y añadir la columna indexada `phone_normalized` en [`api/app/models/customer.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/models/customer.py) con backfill determinista de números telefónicos existentes.
  - **Servicio de Dominio de Clientes (`api/`)**:
    - Creación de [`api/app/services/customers/service.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/services/customers/service.py) con la lógica para normalización telefónica (`normalize_phone`), alta manual de clientes sin contraseña (`create_manual_customer`), generación de correo técnico placeholder (`@clientes.iqissmexico.local`) cuando no se proporcione email, y activación de cuentas existentes sin duplicar registros (`find_claimable_customer_for_registration`, `activate_claimed_customer`).
  - **Endpoints y Seguridad Anti-Account Takeover (`api/`)**:
    - Nuevo endpoint administrativo `POST /api/admin/customers` en [`api/app/api/admin_customers.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/admin_customers.py) para alta de empresas con origen `direct_sales` y habilitación inmediata en Foro (`forum_enabled=True`).
    - Enriquecimiento del esquema `AdminCustomerResponse` con banderas `has_password` y `has_real_email`.
    - Modificación de `POST /api/portal/auth/register` en [`api/app/api/portal_auth.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/portal_auth.py) para reclamar y activar clientes pre-registrados por correo o por teléfono normalizado cuando su email en base de datos sea placeholder, bloqueando con `409 Conflict` si ya contaban con un correo real distinto para evitar secuestro de cuentas por teléfonos públicos, bloqueando cuentas suspendidas con `403 Forbidden` y rechazando el registro de correos con el dominio técnico interno reservado.
    - Bloqueo de inicio de sesión (`401 Unauthorized`) y de recuperación de contraseña en `/forgot-password` para cuentas sin contraseña definida o con correo técnico placeholder.
    - Sincronización de `phone_normalized` en altas vía checkout ([`api/app/api/public_catalog.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/public_catalog.py)) y concesión de rol de cliente ([`api/app/api/admin_users.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/admin_users.py)), así como guardas de no-envío de emails automáticos a dominios `.local` en [`api/app/services/subscription_service.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/services/subscription_service.py).
    - Suite de pruebas unitarias exhaustiva en [`api/tests/test_manual_customers.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/tests/test_manual_customers.py).
  - **Interfaz Administrativa de Clientes (`web/`)**:
    - Actualización de [`web/src/app/(admin)/admin/customers/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/(admin)/admin/customers/page.tsx) con el botón primario **+ Nuevo Cliente**, modal accesible de registro manual con atajo `Escape`, validaciones en vivo, badges visuales de origen (*Cliente Físico*), portal (*Sin acceso al portal*) y soporte para edición de clientes sin correo electrónico registrado.

### Corregido

- **Reducción de Ruido en Sentry para Rechazos Esperados del Webhook de WhatsApp (`api/`) [IQMX-MAIN-API-8]**:
  - Degradación de `logger.error` a `logger.warning` en [`verify_whatsapp_signature`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/lib/security.py#L144-L190) cuando falta la cabecera `X-Hub-Signature-256`, el formato no inicia con `sha256=` o la firma HMAC no coincide, manteniendo intactas las respuestas HTTP `401` y `400`.
  - Cobertura de pruebas unitarias para los tres escenarios de rechazo sin invocación a `logger.error` en [`api/tests/test_webhooks.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/tests/test_webhooks.py).

### Mejorado

- **Observabilidad y Trazabilidad de Logs en Sentry (`api/`) [IQMX-MAIN-API-B]**:
  - Configuración explícita de `attach_stacktrace=True` y `LoggingIntegration(level=logging.INFO, event_level=logging.ERROR)` en `sentry_sdk.init` dentro de [`api/app/main.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/main.py#L36-L45) para adjuntar pila de ejecución completa a futuros eventos originados desde loggers.

---

## [1.27.0] - 2026-11-25

### Añadido

- **Respuestas Anidadas en MCP y Renderizado Markdown con UX Mejorada en Foro (`api/` & `web/`)**:
  - **Estructura Jerárquica de Respuestas (`replies`) en MCP (`api/`)**:
    - Actualización de `get_thread_detail` en [`api/app/services/forum/service.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/services/forum/service.py) con soporte para el parámetro `nested=True` sin romper compatibilidad existente (`nested=False` por defecto).
    - Agrupación estructurada de respuestas anidadas dentro de la propiedad `replies: [...]` en cada mensaje principal (`parent_post_id is None`), paginando por mensajes principales para garantizar que ninguna respuesta quede separada de su mensaje padre entre páginas.
    - Exposición de `total_messages` (total combinado de principales y respuestas) junto a `posts_total` (total de mensajes principales) en la herramienta MCP `get_thread` ([`api/app/mcp/server.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/mcp/server.py)).
    - Pruebas unitarias de regresión en [`api/tests/test_forum_service.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/tests/test_forum_service.py) y pruebas de integración RPC en [`api/tests/test_mcp_server.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/tests/test_mcp_server.py).
  - **Renderizado Markdown Completo (CommonMark + GFM) en el Foro (`web/`)**:
    - Integración de `react-markdown`, `remark-gfm` y `remark-breaks` en [`web/package.json`](file:///Users/laclavees12345/code/iqissmexico/main/web/package.json).
    - Nuevo componente cliente [`ForumMarkdown.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/components/admin/foro/ForumMarkdown.tsx) seguro contra XSS (sin `rehype-raw`), con formateo visual limpio para encabezados `h1`–`h4`, negritas, cursivas, listas ordenadas y con viñetas, citas (`blockquote`), bloques de código con scroll horizontal, tablas responsivas y enlaces externos seguros (`target="_blank" rel="noopener noreferrer"`).
    - Resaltado automático de menciones tipo `@usuario` (ej. `@danna-muse`, `@angy-go`, `@chava-galindo`) con badges semánticos en azul e indicador especial en ámbar para `@all`, discriminando correos electrónicos y bloques de código.
  - **Experiencia de Usuario (UX) Optimizada en el Hilo del Foro (`web/`)**:
    - **Respuesta Inline Contextual**: Al hacer clic en "Responder" en cualquier publicación, se despliega un formulario inline justo debajo del mensaje padre con foco automático (`autoFocus`), indicador de a quién se responde y atajo de teclado rápido `Ctrl+Enter` / `Cmd+Enter` para enviar.
    - El compositor inferior queda reservado exclusivamente para la creación de nuevos mensajes principales sin perder borradores.
    - **Recarga Silenciosa y Automática**: Botón manual "Actualizar" con animación de carga e indicador de última hora de actualización (`Actualizado HH:MM`), junto a un selector "Auto 30s" que actualiza el hilo de discusión en segundo plano cada 30 segundos (con pausa automática al ocultar la pestaña y reactivación inmediata al volver) sin desmontar la pantalla ni borrar el texto que el usuario esté escribiendo.
- **Soporte de Archivos Adjuntos en Foro y Servidor MCP (`api/`, `web/` & MCP) [SPEC-006]**:
  - **Persistencia y Modelo de Datos (`api/`)**: Nuevo modelo `ForumAttachment` en [`api/app/models/forum_attachment.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/models/forum_attachment.py) y migración Alembic `f6a7b8c9d0e1_create_forum_attachments.py` para adjuntos vinculados a temas (`thread_id`) o mensajes individuales (`post_id`).
  - **Almacenamiento Desacoplado y Seguro (`api/`)**: Módulo [`api/app/services/forum/storage.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/services/forum/storage.py) con `LocalForumStorage` y protección estricta contra path traversal (`safe_filename` y normalización de rutas en `FORUM_UPLOADS_DIR`).
  - **Validación Estricta de Archivos**: Inspección de magic bytes en [`api/app/services/forum/service.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/services/forum/service.py) para tipos permitidos (`.png`, `.jpg`, `.jpeg`, `.webp`, `.pdf`, `.docx`, `.xlsx`, `.csv`, `.txt`, `.md`), límite de 10 MB por archivo y tope de hasta 5 adjuntos por hilo o mensaje.
  - **Endpoints REST Administrativos (`api/`)**:
    - `POST /api/admin/forum/threads/{thread_id}/attachments`: Carga multipart con retorno de metadatos del adjunto.
    - `GET /api/admin/forum/attachments/{attachment_id}/download`: Descarga/visualización inline con cabecera `X-Content-Type-Options: nosniff`.
    - `DELETE /api/admin/forum/attachments/{attachment_id}`: Eliminación de archivo físico y registro en base de datos.
  - **Herramienta MCP para Agentes (`api/`)**: Nueva tool `get_attachment` en [`api/app/mcp/server.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/mcp/server.py) para que los bots lean contenido de adjuntos (UTF-8 para texto y base64 para binarios/imágenes) con aislamiento multi-inquilino por empresa.
  - **Componente y UX de Adjuntos en Frontend (`web/`)**:
    - Componente [`web/src/components/admin/foro/ForumAttachments.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/components/admin/foro/ForumAttachments.tsx) con selector de archivos, previsualización de imágenes (`Blob` URL), chips de estado y botón de descarga autenticada con token JWT.
    - Integración en la modal de creación de tema ([`web/src/app/(admin)/admin/foro/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/(admin)/admin/foro/page.tsx)) y en el hilo de discusión ([`web/src/app/(admin)/admin/foro/[id]/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/(admin)/admin/foro/[id]/page.tsx)).
- **Compositor Sticky Minimalista en Hilo del Foro (`web/`)**:
  - Barra de composición inferior fijada (`sticky bottom-3 z-20`) con fondo translúcido y desenfoque (`backdrop-blur-md`), diseño minimalista colapsado a 1 sola línea por defecto y expansión a 3 líneas con selector de adjuntos, soporte de atajo `Ctrl+Enter` / `Cmd+Enter` y botón de minimizar para facilitar la lectura en hilos largos.

### Corregido

- **Normalización de Zona Horaria UTC en API y Presentación Local en Frontend (`api/` & `web/`) [SPEC-006]**:
  - **Serialización UTC Explícita (`api/`)**: Helper `format_utc_iso` en [`api/app/services/forum/service.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/services/forum/service.py) y tipo anotado `UtcDateTime` con `PlainSerializer` en esquemas Pydantic de [`api/app/api/admin_forum.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/admin_forum.py) y MCP para garantizar el sufijo `Z` en todas las fechas devueltas al cliente.
  - **Formateo en Hora Local del Navegador (`web/`)**: Utilidad [`web/src/lib/date.ts`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/lib/date.ts) que parsea fechas UTC y las formatea a la zona horaria del cliente vía `Intl.DateTimeFormat`, resolviendo la discrepancia horaria observada en el panel administrativo.

---

## [1.26.0] - 2026-11-24

### Añadido

- **Foro Colaborativo y Servidor MCP para Bots (`api/` & `web/`) [SPEC-005]**:
  - **Servidor MCP Streamable HTTP en `/mcp` (`api/`)**:
    - Montaje del servidor Model Context Protocol sobre transporte Streamable HTTP en el endpoint `/mcp`.
    - Autenticación estricta con Bearer Token validando roles de bot (`role == "bot"`), estado activo (`is_active=True`) y vigencia opcional sin expiración forzosa.
    - Exposición de 5 herramientas MCP especializadas:
      - `list_companies`: Consulta el catálogo de clientes/empresas con soporte para filtro por nombre (`query`) y filtro opcional por habilitación de foro (`forum_enabled`).
      - `list_threads`: Lista temas de discusión filtrables por empresa (`customer_id`) y estado (`status`: `open`, `in_progress`, `closed`, `archived`), restringido al scope de la empresa asignada al bot (o multiorganización si no tiene restricción).
      - `get_thread`: Obtiene el detalle de un hilo y sus mensajes con soporte para paginación eficiente (`page` y `page_size`).
      - `create_thread`: Permite a los bots proponer nuevos temas y requerimientos asignados a una empresa.
      - `post_message`: Publica aportaciones, ideas o comentarios devolviendo el payload completo del mensaje y los datos enriquecidos del autor (`id`, `name`, `type`, `role`).
    - Control de tasa de peticiones con Redis / almacenamiento en memoria (`MCP_RATE_LIMIT_READ_PER_MIN=60`, `MCP_RATE_LIMIT_WRITE_PER_MIN=10`).
  - **Módulo de Administración de Bots y Tokens (`/admin/users`)**:
    - Pestaña **Bots y Accesos MCP** en la interfaz de gestión de usuarios (`web/src/app/(admin)/admin/users/page.tsx`).
    - Modal de alta para bots con asignación opcional de empresa (`customer_id`), propósito y generación de token seguro en un solo paso con botón para copiar al portapapeles.
    - Revocación y reactivación instantánea de credenciales MCP.
  - **Panel del Foro Colaborativo (`/admin/foro`)**:
    - Vista general de temas y requerimientos en [`web/src/app/(admin)/admin/foro/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/(admin)/admin/foro/page.tsx) con filtrado por empresa, estado, búsqueda por texto y modal de creación de nuevos temas.
    - Vista interactiva de hilo en [`web/src/app/(admin)/admin/foro/[id]/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/(admin)/admin/foro/[id]/page.tsx) estilo discusión/foro con identificación visual de autor (Bot vs Administrador), cambio de estado (`open`, `in_progress`, `closed`, `archived`) y editor de respuestas.
    - Inclusión del módulo **Foro Colaborativo** en la barra lateral del panel administrativo (`web/src/app/(admin)/admin/layout.tsx`).
  - **Control de Empresas Habilitadas para Foro (`/admin/customers`)**:
    - Nueva columna y toggle interactivo **Foro** en [`web/src/app/(admin)/admin/customers/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/(admin)/admin/customers/page.tsx) para activar o desactivar la participación de cada cliente en el foro colaborativo.
  - **Migraciones de Base de Datos (Alembic)**:
    - Migración `d4e5f6a7b8c9`: Creación de tablas `forum_threads`, `forum_posts`, `bot_profiles`, `api_tokens` y adición del valor `bot` al tipo enum `userrole`.
    - Migración `e5f6a7b8c9d0`: Adición de la columna `forum_enabled` (boolean, default True) en la tabla `customers`.

---

## [1.25.0] - 2026-11-19

### Añadido

- **Guía Ejecutiva, Presentación y Cumplimiento de la Reforma Laboral 2027 (`web/`)**:
  - **Presentación Ejecutiva en PDF Descargable**:
    - Generación automatizada mediante Chrome Headless del documento oficial en alta resolución: [`web/public/downloads/reforma-laboral-2027-checador-facial.pdf`](file:///Users/laclavees12345/code/iqissmexico/main/web/public/downloads/reforma-laboral-2027-checador-facial.pdf) (9 láminas panorámicas 16:9).
    - Contenido estructurado: decreto constitucional DOF marzo 2026, escalonamiento a 46h (2027) y 40h (2028-2030), multas de \$29,000 a \$580,000+ MXN por inspección STPS, autodiagnóstico con preguntas detonadoras, arquitectura biométrica facial offline-first (ONNX + MiniFASNet), cumplimiento LFPDPPP, opciones genéricas e infraestructura a la medida (on-premise / hardware adaptable como tabletas y PCs), y canal directo con WhatsApp oficial `+52 314 156 0219`.
    - Script de compilación reproducible en [`web/scripts/build-guia-2027-pdf.mjs`](file:///Users/laclavees12345/code/iqissmexico/main/web/scripts/build-guia-2027-pdf.mjs).
  - **Página Web Interactiva de la Guía (`/guia-jornada-2027`)**:
    - Nueva ruta pública en [`web/src/app/guia-jornada-2027/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/guia-jornada-2027/page.tsx) con visualización de láminas, carrusel responsivo, autodiagnóstico interactivo para patrones, descarga directa del PDF e integración de contacto vía WhatsApp.
    - Metadatos optimizados para SEO y OpenGraph en [`web/src/app/guia-jornada-2027/layout.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/guia-jornada-2027/layout.tsx) e inclusión en [`web/src/app/sitemap.ts`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/sitemap.ts).
  - **Assets Vectoriales Profesionales (SVGs)**:
    - 6 diagramas vectoriales para presentación y web en [`web/public/images/checador/deck/`](file:///Users/laclavees12345/code/iqissmexico/main/web/public/images/checador/deck/): línea de tiempo 2026-2030, riesgos de incumplimiento e inspección STPS, arquitectura del quiosco offline-first, flujo de privacidad biométrica LFPDPPP, matriz de autodiagnóstico empresarial y comparativa de despliegue genérico vs a la medida (on-premise).
  - **Alineación en la Landing de Ventas (`/landingpage/checador`)**:
    - Banner y botón de acceso a la presentación ejecutiva y descarga del PDF desde [`web/src/app/landingpage/checador/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/landingpage/checador/page.tsx).
    - Unificación del número de atención telefónica y WhatsApp corporativo al oficial: `+52 314 156 0219`.
  - **Estilos de Impresión CSS**:
    - Soporte para saltos de página y renderizado de presentaciones en [`web/src/app/globals.css`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/globals.css).

---

## [1.24.0] - 2026-11-18

### Añadido

- **Vistas Reales y Adaptación Visual en la Landing de Checador Facial (`web/`)**:
  - **Módulo Visual del Quiosco en el Hero (`/landingpage/checador`)**:
    - Integración de vista previa interactiva de la **Terminal Quiosco (`/kiosk`)** en [`web/src/app/landingpage/checador/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/landingpage/checador/page.tsx), mostrando reloj digital en vivo, estado de red y botones de marcaje directo (`REGISTRAR ENTRADA`, `REGISTRAR SALIDA`, pausas de comida).
    - Incorporación de fotografía optimizada de colaborador industrial mexicano mirando a cámara ([`web/public/images/checador/empleado-fabrica.png`](file:///Users/laclavees12345/code/iqissmexico/main/web/public/images/checador/empleado-fabrica.png)) con mirilla óptica de 4 esquinas, badge de prueba de vida activa y banner de confirmación de asistencia.
    - Aplicación de mejores prácticas modernas con prioridad LCP (`fetchPriority="high"` sobre el pliegue).
  - **Sección Visual *"Así funciona Checador Facial en tu operación diaria"***:
    - **Bloque 1 (Terminal Quiosco en Sucursal)**: Recreación fiel de la interfaz de la tableta (`/kiosk`) para una empresa de demostración (*Manufacturas del Norte · Planta Monterrey · Acceso Principal*), mostrando controles de marcaje, total de colaboradores activos y estado listo sin datos sensibles ni errores de desarrollo.
    - **Bloque 2 (Panel de Control y Reportes de Jornada)**: Recreación fiel del panel administrativo (`/dashboard`) con menú lateral limpio (*Laura Gómez · Administradora*), tarjetas de KPIs diarios (asistencias, retardos, turnos en curso, intentos rechazados por prueba de vida) y tablas completas con datos realistas para **Cumplimiento Semanal de Jornada** y **Registros Recientes de Asistencia** (con filtro de estado y evidencias locales de 15 días).
    - **Bloque 3 (Enrolamiento Biométrico y Vinculación de Terminales)**: Demostración visual de los módulos de **Colaboradores** (`/empleados`) con formulario de enrolamiento facial (3 capturas sin almacenamiento de fotos crudas y consentimiento LFPDPPP) y **Dispositivos** (`/dispositivos`) con terminales vinculadas y generación de código QR / PIN de 6 dígitos.
  - **Privacidad y Limpieza**:
    - Eliminación completa de capturas crudas con datos sensibles y rostros personales del repositorio (`checador/public/screenshorts/`).

---

## [1.23.0] - 2026-11-14

### Añadido

- **Membresías Dinámicas desde Base de Datos en Checador Facial (`web/`)**:
  - **Landing Comercial (`/landingpage/checador`)**:
    - Conexión dinámica en [`web/src/app/landingpage/checador/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/landingpage/checador/page.tsx) hacia el endpoint público `GET /api/public/products/checador/plans?include_free=true`, eliminando precios y límites estáticos en duro.
    - Renderizado responsivo de planes directamente desde los registros de PostgreSQL (`name`, `price_mxn`, `billing_interval`, `description` y `features_payload`: `max_empleados`, `max_dispositivos`, `max_sucursales`, `horas_semanales_max`, `cloud_evidences_enabled` y `extra_roles_enabled`).
    - Estado de carga y tarjeta de respaldo *"Membresías en actualización"* con enlace a WhatsApp para cotización asistida en caso de que aún no existan planes activos.
    - Ajuste en [`web/src/app/landingpage/checador/layout.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/landingpage/checador/layout.tsx) para no fijar precios estáticos en el esquema JSON-LD (`SoftwareApplication`).
  - **Portal de Clientes (`/portal/checador`)**:
    - Consulta dinámica en [`web/src/app/(customers)/portal/checador/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/(customers)/portal/checador/page.tsx) del catálogo público de Checador, mostrando el precio real del plan de pago y cuotas configuradas en base de datos en lugar de textos fijos.
- **Creación de Productos y Asignación Dinámica de Membresías (`web/` & `api/`)**:
  - **Interfaz Administrativa de Productos (`/admin/products`)**:
    - Nuevo modal y botón **Nuevo Producto** en [`web/src/app/(admin)/admin/products/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/(admin)/admin/products/page.tsx) para dar de alta productos directamente en el catálogo sin requerir scripts manuales o acceso por SSH.
    - Botón de autocompletado rápido **Autocompletar Checador Facial** que rellena automáticamente nombre, `slug` (`checador`), URL del servicio, endpoint M2M (`/api/provision/tenant`), ruta de landing (`/landingpage/checador`) y descripción.
    - Selector obligatorio de **Producto Asociado** tanto en el modal de **Nuevo Plan de Membresía** como en el de **Editar Plan**, permitiendo vincular explícitamente cada membresía al producto deseado o reasignarla entre productos.
    - Botones de plantillas rápidas en la creación de planes (**Plantilla Checador Trial ($0)**, **Plantilla Checador Básico ($520)** y **Plantilla CRM**) para auto-configurar en un solo clic los metadatos y el JSON de `features_payload`.
    - Actualización de etiquetas en las tarjetas de planes para reflejar de forma genérica `"Configuración del Plan (features_payload):"`.
  - **Endpoints y Seguridad Backend (`api/`)**:
    - Ampliación de `POST /api/admin/catalog/products` en [`api/app/api/admin_catalog.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/admin_catalog.py) con soporte para `provision_endpoint` opcional y cifrado automático en reposo de `api_secret_encrypted` para productos conocidos (`checador` o `crm`) usando la clave de encriptación de tokens.
    - Soporte para reasignación de producto en `PATCH /api/admin/catalog/plans/{plan_id}` con validación de existencia del producto destino (`404`) y prevención de colisión por `slug` duplicado (`409`).
    - Actualización del `landing_path` en [`api/app/db/seed_catalog.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/db/seed_catalog.py) hacia `/landingpage/checador`.
    - Pruebas unitarias de regresión en [`api/tests/test_catalog_and_plans.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/tests/test_catalog_and_plans.py) (`test_admin_create_product_and_assign_plan_to_selected_product`).

---

## [1.22.0] - 2026-11-13

### Añadido

- **Landing Comercial Especializada `/landingpage/checador` (`web/`)**:
    - Nueva landing comercial institucional en [`web/src/app/landingpage/checador/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/landingpage/checador/page.tsx) y [`layout.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/landingpage/checador/layout.tsx) orientada a tomadores de decisión, destacando beneficios clave (reconocimiento facial con prueba de vida, operación continua incluso sin internet, cumplimiento de jornada laboral y LFPDPPP, vinculación ágil por QR).
    - Desglose transparente de precios: **Prueba Gratuita de 1 mes ($0 MXN)** y **Plan Básico ($520 MXN/mes)**, sección de preguntas frecuentes y llamadas a la acción directas hacia autogestión en `/portal/checador` y asesoría por WhatsApp.
    - Integración de la landing en la navegación global: [`Navbar.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/components/Navbar.tsx), [`Footer.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/components/Footer.tsx), catálogo [`ProductCatalogGrid.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/components/landing/ProductCatalogGrid.tsx) y [`sitemap.ts`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/sitemap.ts).
- **SEO, Indexado de Motores, Agentes de IA e Identidad Visual (`checador/`)**:
    - **Identidad de Marca**: Favicon e icono SVG de alta resolución con la paleta oficial IQISS en [`checador/src/app/icon.svg`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/icon.svg) para visualización inmediata en pestañas del navegador y accesos directos.
    - **Metadatos y Rastreo Público**:
      - Plantilla de títulos y metadata global en [`checador/src/app/layout.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/layout.tsx) con `metadataBase`, OpenGraph, Twitter Cards y etiquetas `robots`.
      - Archivos estándar de indexación [`checador/src/app/robots.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/robots.ts) (permite `/login`, `/privacidad`, `/kiosk`; protege rutas `/admin`, `/api` y privadas) y [`checador/src/app/sitemap.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/sitemap.ts).
    - **Página de Login Optimizada para IA y Motores**:
      - Conversión de [`checador/src/app/(auth)/login/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/(auth)/login/page.tsx) a Server Component con metadatos canónicos y bloque JSON-LD estructurado (`SoftwareApplication`) que describe las capacidades de la aplicación a motores y agentes de IA.
      - Componente cliente [`LoginClient.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/auth/LoginClient.tsx) con enlace comercial hacia la landing page institucional y contención responsiva móvil sin desbordamiento horizontal.
- **Módulo de Administración Interna de Checador Facial (`web/` & `api/`)**:
  - **Panel de Control Central (`/admin/checador`)**:
    - Nueva interfaz administrativa en [`web/src/app/(admin)/admin/checador/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/(admin)/admin/checador/page.tsx) con búsqueda, paginación, métricas de uso vs. límites (colaboradores, terminales, sucursales), estado operativo y vigencia de membresía.
    - Modal de configuración con pestañas de **Cuenta y Vigencia** (edición de razón social, RFC, zona horaria y botones rápidos de extensión `+30 días` / `+1 año`), **Límites y Módulos** (evidencias en la nube, roles extra, jornada semanal) y **JSON Avanzado**.
    - Acciones rápidas de sincronización M2M de plan (`Sync`), suspensión/reactivación manual y restablecimiento de contraseña temporal para soporte técnico.
    - Integración de **Gestión Checador** en la barra lateral administrativa ([`web/src/app/(admin)/admin/layout.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/(admin)/admin/layout.tsx)).
  - **Endpoints Administrativos Centrales (`api/`)**:
    - Nuevo router protegido [`api/app/api/admin_checador.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/admin_checador.py) registrado en [`api/app/main.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/main.py):
      - `GET /api/admin/checador/tenants`: Reporte consolidado de organizaciones, métricas activas y suscripción en `public`.
      - `PATCH /api/admin/checador/tenants/{org_id}/override`: Modificación de datos de cuenta (sincronizando `company_name`), vigencia de membresía (normalizada a UTC naive) y límites M2M hacia Checador.
      - `POST /api/admin/checador/tenants/{org_id}/sync-plan`: Despacho M2M de cuotas y características del plan contratado.
      - `POST /api/admin/checador/tenants/{org_id}/status`: Control manual de estado operativo (`activo`, `suspendido`, `cancelado`).
      - `POST /api/admin/checador/tenants/{org_id}/reset-owner-password`: Generación de contraseña temporal con forzado de cambio al primer ingreso (`mustChangePassword: true`).
- **Microservicio Checador Facial MVP (`checador/`)**:
  - **Core Multi-Tenant, Base de Datos y Seguridad**:
    - Esquema PostgreSQL dedicado (`checador`) con Drizzle ORM ([`checador/src/lib/db/schema.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/lib/db/schema.ts)), migraciones automáticas al arranque (`scripts/migrate.mjs`) incluyendo `pin_auditoria_hash` ([`0001_elite_calypso.sql`](file:///Users/laclavees12345/code/iqissmexico/main/checador/drizzle/0001_elite_calypso.sql)) y `must_change_password` ([`0002_young_maria_hill.sql`](file:///Users/laclavees12345/code/iqissmexico/main/checador/drizzle/0002_young_maria_hill.sql)).
    - Endpoints M2M (`/api/provision/tenant`, `/api/provision/tenant/[id]/features`, `/api/provision/tenant/[id]/status`, `/api/provision/reset-owner-password`) con autenticación HMAC-SHA256 / Bearer.
  - **Quiosco PWA Offline y Motor Biométrico (`onnxruntime-web` + Dexie.js)**:
    - Ruta [`/kiosk`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/kiosk/KioskApp.tsx) con detección facial, prueba de vida anti-suplantación y embeddings 512d ejecutados en dispositivo, almacenamiento local en IndexedDB, sincronización automática con `/api/sync/*` y purga de bajas.
    - Vinculación rápida por **código QR** (`/dispositivos` → `/kiosk?pin=<PIN>`) mediante [`DevicePairingQr.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/admin/DevicePairingQr.tsx) con lectura automática del parámetro `pin` en [`KioskApp.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/kiosk/KioskApp.tsx).
    - Auditoría local protegida por PIN salteado con SHA-256 por organización ([`audit-pin.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/lib/security/audit-pin.ts)), sin PIN genérico, con cierre de sesión y purga local automática al rotar el PIN o desvincular la terminal.
  - **Panel Administrativo, Primer Ingreso y Cumplimiento LFPDPPP**:
    - Gestión de empleados, horarios, sucursales, dispositivos, asistentes, marca blanca y configuración ([`AdminShell.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/admin/AdminShell.tsx), [`DevicesClient.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/admin/DevicesClient.tsx), [`ConfiguracionClient.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/admin/ConfiguracionClient.tsx)).
    - Modal obligatorio de contraseña definitiva al primer inicio de sesión ([`InitialPasswordModal.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/admin/InitialPasswordModal.tsx)) y tarjeta de cambio de contraseña propio en `/configuracion`.
    - Ruta pública indexable [`/privacidad`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/legal/AboutPrivacyContent.tsx) con aviso LFPDPPP, controles técnicos de seguridad y obligaciones de la empresa contratante.
- **Integración en Catálogo y Portal de Clientes (`api/` & `web/`)**:
  - Planes `checador-trial` (1 mes gratis) y `checador-basic` (\$520 MXN/mes) en [`seed_catalog.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/db/seed_catalog.py) y endpoints de aprovisionamiento en [`portal_checador.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/portal_checador.py).
  - Nueva vista de autogestión en [`web/src/app/(customers)/portal/checador/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/(customers)/portal/checador/page.tsx) y enlace en [`portal/layout.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/(customers)/portal/layout.tsx).
  - Actualización de [`web/src/app/privacidad/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/privacidad/page.tsx) y [`web/src/app/terminos/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/terminos/page.tsx) para indicar avisos específicos por producto.
- **Harness Agéntico y Memoria por Nodos (`AGENTS.md`, `.agents/`, `02-docs/`)**:
  - Protocolo transversal en [`harness-protocol.md`](file:///Users/laclavees12345/code/iqissmexico/main/.agents/rules/harness-protocol.md) y [`iqmx-architecture-reviewer/SKILL.md`](file:///Users/laclavees12345/code/iqissmexico/main/.agents/skills/iqmx-architecture-reviewer/SKILL.md) con Triage (Sencilla vs. Compleja), `spec.md`, Builder, Revisores independientes y Evaluador (máx. 3 intentos), respaldado por grafo de memoria local `02-docs/` (ignorado en `.gitignore`) y backlogs en [`checador/docs/MEJORAS_BACKLOG.md`](file:///Users/laclavees12345/code/iqissmexico/main/checador/docs/MEJORAS_BACKLOG.md) y [`web/docs/MEJORAS_BACKLOG.md`](file:///Users/laclavees12345/code/iqissmexico/main/web/docs/MEJORAS_BACKLOG.md).

### Modificado

- **Ampliación de Contrato M2M en Checador Facial (`checador/`)**:
  - [`checador/src/services/provision/tenant.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/services/provision/tenant.ts) y [`checador/src/app/api/provision/tenant/[id]/features/route.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/api/provision/tenant/%5Bid%5D/features/route.ts): Soporte para actualización de datos fiscales y operativos de la cuenta (`nombre`, `razonSocial`, `rfc`, `zonaHoraria`) con validación Zod y bitácora en `audit_logs`.
- **Lenguaje Claro y Experiencia Móvil (+40 años) (`checador/`)**:
  - Eliminación de tecnicismos visibles (`512d`, `pgvector`, `PostgreSQL`, `SaaS`, `offline-first`, `fotos crudas`) en [`empleados/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/(admin)/empleados/page.tsx), [`EmployeesClient.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/admin/EmployeesClient.tsx), [`login/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/(auth)/login/page.tsx), [`layout.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/layout.tsx) y [`manifest.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/manifest.ts), adoptando términos accesibles (*"Colaboradores y Registro Facial"*, *"Capturas de Rostro"*, *"Rostro verificado"*).
  - Optimización de tamaños táctiles y tipografía (`text-sm`, botones `min-h-[40px]` y `min-h-[44px]`) para lectura cómoda en smartphones y tablets.
- **Control de Acceso RBAC para Rol Asistente (`RH_ASSISTANT`)**:
  - En [`AdminShell.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/admin/AdminShell.tsx): Ocultación del módulo **Asistentes** para usuarios no-`ORG_ADMIN` y renombrado de **Configuración** a **Mi Cuenta**.
  - En [`asistentes/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/(admin)/asistentes/page.tsx): Redirección estricta del lado del servidor hacia `/dashboard` para cualquier rol sin privilegios de administrador principal.
  - En [`configuracion/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/(admin)/configuracion/page.tsx) y [`ConfiguracionClient.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/admin/ConfiguracionClient.tsx): Ocultación del formulario de identidad de marca, jornada laboral y PIN de auditoría para asistentes, dejando exclusivamente visible la tarjeta de cambio de contraseña propia.
- **Gestión de Dispositivos y UX Móvil (`checador/`)**:
  - Separación de acciones en [`devices.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/services/admin/devices.ts) y [`DevicesClient.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/admin/DevicesClient.tsx): **Desvincular** invalida el token actual en Redis y genera nuevo PIN/QR; **Eliminar** borra dispositivos sin historial o archiva (`activo: false`) los que ya tienen checadas.
  - Reordenamiento responsivo en [`KioskApp.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/components/kiosk/KioskApp.tsx) para mostrar cámara arriba y botones de marcaje debajo en móviles sin scroll.
  - Login en [`checador/src/app/(auth)/login/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/(auth)/login/page.tsx) con enlace directo a `/kiosk`, badge **Cumplimiento LFPDPPP** enlazado a `/privacidad` y eliminación del footer duplicado.
  - Habilitación de orígenes `ngrok` en [`checador/next.config.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/next.config.ts).

### Corregido

- **Aislamiento Multi-Tenant en Restablecimiento de Contraseñas (`checador/`)**:
  - [`checador/src/services/provision/tenant.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/services/provision/tenant.ts): Se agregó validación obligatoria en `resetOwnerPassword` para abortar inmediatamente con error 404 si `externalCustomerId` no resuelve una organización válida o si no se especifican filtros unívocos, previniendo reseteos erróneos de cuentas ajenas.
- **Payload M2M de Restablecimiento en Portal de Clientes (`api/` & `web/`)**:
  - [`api/app/api/portal_checador.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/portal_checador.py): Corrección del payload enviado a `/api/provision/reset-owner-password` para despachar `externalCustomerId` y `password` en lugar de llaves incompatibles, resolviendo el error de restablecimiento de contraseña temporal desde [`/portal/checador`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/(customers)/portal/checador/page.tsx).
- **Cálculo de Jornada y Métricas (`checador/`)**:
  - [`attendance-compliance.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/services/reports/attendance-compliance.ts) cierra el día como `completo` cuando existen `Entrada` y `Salida` aunque se haya omitido `Fin Comida`.
  - [`dashboard/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/(admin)/dashboard/page.tsx) y [`attendance/route.ts`](file:///Users/laclavees12345/code/iqissmexico/main/checador/src/app/api/admin/reports/attendance/route.ts) contabilizan `Asistencias Hoy` por colaboradores únicos en lugar de eventos totales.

---

## [1.21.0] - 2026-11-10

### Añadido

- **Motor de Prospección Comercial Inteligente (Fases 1, 2 y 3) (`api/` & `web/`)**:
  - **Modelos y Persistencia Relacional**:
    - Nuevas entidades [`ProspectingCampaign`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/models/prospecting.py), [`ProspectingBusiness`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/models/prospecting.py) y [`ProspectingSource`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/models/prospecting.py) en PostgreSQL.
    - Migraciones Alembic aplicadas:
      - `f1a2b3c4d5e6`: Creación de tablas de prospección y campañas.
      - `a1b2c3d4e5f6`: Scores bimodales (`denue_score` 0-50, `digital_score` 0-50), `contact_channel` y evaluación LLM.
      - `b2c3d4e5f6a7`: Campos de rastreo de email (`email_sent_at`, `email_message_id`, `email_delivery_status`, `email_delivered_at`, `email_opened_at`, `email_clicked_at`).
      - `c3d4e5f6a7b8`: Ampliación del campo `disqualification_reason` a `TEXT` para admitir explicaciones analíticas extensas del LLM sin truncamiento de datos.
    - Algoritmo de scoring híbrido en SQLAlchemy con `@hybrid_property total_score` para ordenación nativa por completitud de datos DENUE y señales digitales.
    - Manejo resiliente de transacciones en [`api/scripts/prospecting_tasks.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/scripts/prospecting_tasks.py) con `db.rollback()` explícito por iteración para evitar bloqueos por `PendingRollbackError`.
  - **Integraciones y Servicios de Fondo**:
    - Cliente oficial de la API de DENUE (INEGI) en [`api/app/services/prospecting/denue_client.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/services/prospecting/denue_client.py) con paginación y normalización municipal.
    - Scraper ético ligero y enriquecedor web en [`api/app/services/prospecting/enrichment_scraper.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/services/prospecting/enrichment_scraper.py) con detección de enlaces de WhatsApp, sistemas de reservas y búsqueda en DuckDuckGo.
    - Evaluador LLM con LangChain + OpenRouter en [`api/app/services/prospecting/llm_evaluator.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/services/prospecting/llm_evaluator.py) generando briefings internos para el equipo comercial (diagnóstico, estrategia de venta recomendada y servicios aplicables).
    - Tarea CLI unificada en [`api/manage.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/manage.py) y [`api/scripts/prospecting_tasks.py`](file:///Users/laclavees12345/code/iqissmexico/main/api/scripts/prospecting_tasks.py) (`python manage.py prospecting:run-batch --limit 10`) con throttling de 1.0s para ejecución programada en Coolify.
  - **Plantilla Oficial y Despacho en Mailtrap**:
    - Creación de la plantilla comercial `Prospección Comercial: Soluciones Digitales para Negocios` (UUID `0d146921-fad6-4e2b-98cb-debdde390655`) vía API de Mailtrap, alineada a la identidad visual de IQISSMexico.
    - Endpoint [`POST /api/admin/prospecting/businesses/{id}/send-email`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/admin_prospecting.py) con generación dinámica de `demo_url` hacia el WhatsApp del CRM (`WA_CRM_NUMBER`) y mensaje inicial pre-formateado.
    - Salvaguarda contra envíos duplicados (`409 Conflict` si ya fue enviado, con opción de bypass `?force=true`).
  - **Endpoints Administrativos de Campañas**:
    - Endpoint [`POST /api/admin/prospecting/campaigns`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/admin_prospecting.py) para la creación y persistencia dinámica de campañas de prospección desde el panel.
  - **Gateway de Webhooks de Mailtrap**:
    - Nuevo endpoint [`POST /api/webhooks/mailtrap`](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/webhooks/mailtrap.py) con verificación de firma HMAC-SHA256 (`Mailtrap-Signature`).
    - Actualización automática de estados de entrega en tiempo real: `delivery` (entregado), `open` (abierto), `click` (interacción con enlaces) y `bounce` (rebotes).
    - Registro de cada evento en la bitácora de auditoría `prospecting_sources`.
  - **Panel Administrativo (Frontend)**:
    - Vista interactiva en [`web/src/app/(admin)/admin/prospecting/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/(admin)/admin/prospecting/page.tsx).
    - Tabla de prospección [`BusinessesRankingTable.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/components/admin/prospecting/BusinessesRankingTable.tsx) con ordenación por Score Total y nombres reales de municipios.
    - Drawer lateral [`BusinessScrapedDrawer.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/web/src/components/admin/prospecting/BusinessScrapedDrawer.tsx) con cierre al hacer clic en el backdrop o tecla Escape.
    - Botón de WhatsApp para apertura de chat directo con plantilla inicial y botón inteligente de envío de Email con estados visuales (`Correo Enviado`, `Correo Entregado`, `Correo Abierto`, `Enlace Clickeado`).
    - Depuración estética de la interfaz de usuario: remoción de etiquetas técnicas CLI (`manage.py`), conteos con paréntesis en pestañas y simplificación de mensajes informativos para el equipo de ventas.

---

## [1.20.0] - 2026-11-03

### Añadido

- **Respuestas Rápidas con Menú Desplegable `/` (Spec 049) (`crm/`)**:
  - **Base de Datos y Persistencia**:
    - Nueva tabla `quick_reply` en esquema multi-tenant con campos `shortcut`, `title`, `content` y ordenación `position` ([`crm/src/lib/db/schema.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/db/schema.ts)).
    - Migración DDL aplicada en schema `crm`: [`crm/drizzle/0031_lonely_nextwave.sql`](file:///Users/laclavees12345/code/iqissmexico/main/crm/drizzle/0031_lonely_nextwave.sql).
  - **Servicios y Lógica Pura**:
    - Validador y utilidades puras en [`crm/src/lib/respuestas-rapidas.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/respuestas-rapidas.ts).
    - Servicio de dominio multi-inquilino en [`crm/src/server/quick-replies.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/quick-replies.ts) con semilla predeterminada para nuevas organizaciones.
    - Endpoints REST `/api/quick-replies` para listado, creación, edición y eliminación.
  - **Interfaz de Usuario y Redacción**:
    - Menú flotante interactivo [`QuickReplyMenu`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/quick-reply-menu.tsx) activable en el compositor de mensajes al teclear `/`, con navegación por teclado (flechas y Enter) y filtrado en tiempo real.
    - Pantalla de administración completa en [`/settings/quick-replies`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/settings/quick-replies-client.tsx) con soporte para variables dinámicas (`{{nombre}}`, `{{empresa}}`, `{{asesor}}`).

- **Notas Internas de Equipo en el Hilo de Conversación (Spec 050) (`crm/`)**:
  - **Aislamiento Estricto y Persistencia**:
    - Nueva tabla `conversation_note` con `organization_id`, `conversation_id`, `user_id` y `content` ([`crm/src/lib/db/schema.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/db/schema.ts)). Las notas nunca se envían al contacto ni se exponen a proveedores externos de IA.
    - Servicio de dominio en [`crm/src/server/notas.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/notas.ts) y rutas REST `/api/conversations/[id]/notes`.
    - Eventos SSE en tiempo real (`note.new` y `note.deleted`) para sincronización multi-agente en [`crm/src/server/events/bus.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/events/bus.ts).
  - **Experiencia en Bandeja**:
    - Pestañas «Responder | Nota interna» en el compositor de mensajes ([`crm/src/components/inbox/composer.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/composer.tsx)) con borde y botón ámbar distintivo para prevenir envíos accidentales.
    - Renderizado intercalado cronológicamente con tarjetas ámbar estilo post-it en [`crm/src/components/inbox/message-thread.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/message-thread.tsx) identificando al autor de la nota y opción de borrado.

- **Borradores Automáticos por Conversación (Spec 051) (`crm/`)**:
  - Persistencia local inmediata de mensajes no enviados en `localStorage` con expiración automática de 7 días ([`crm/src/lib/borradores.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/borradores.ts)).
  - Distintivo visual en color ámbar `Borrador: ...` en la lista de conversaciones ([`crm/src/components/inbox/conversation-list.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/conversation-list.tsx)).
  - Limpieza automática de borradores al cerrar sesión de usuario para proteger la confidencialidad en dispositivos compartidos ([`crm/src/components/app-nav.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/app-nav.tsx)).

- **Notas de Voz Nativas y Reproductor de Audio Avanzado (Spec 044) (`crm/`)**:
  - Grabadora de voz en el navegador ([`VoiceRecorder`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/voice-recorder.tsx)) con temporizador en vivo, botón de descarte y transcodificación de WebM a OGG/Opus compatible con WhatsApp ([`crm/src/lib/audio/webm-ogg.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/audio/webm-ogg.ts)).
  - Endpoint y servicio de envío de audio en [`crm/src/server/whatsapp/nota-de-voz.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/whatsapp/nota-de-voz.ts).
  - Reproductor [`AudioPlayer`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/audio-player.tsx) con visualización de forma de onda SVG interactiva, selector de velocidades (1x, 1.5x, 2x) y compatibilidad total con el bloque de transcripción automática de IA existente.
  - Notificación reactiva SSE `message.media` al finalizar la descarga en segundo plano de adjuntos entrantes.

- **Reenvío Universal y Gestos Táctiles (Spec 059) (`crm/`)**:
  - Diálogo modal accesible [`ForwardDialog`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/forward-dialog.tsx) para reenviar texto, imágenes, documentos y audios hacia cualquier conversación activa con guardas de ventana de 24 h.
  - Servicio de backend en [`crm/src/server/inbox/forward-message.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/inbox/forward-message.ts) con reenvío de archivos binarios entre carpetas del tenant sin re-descargas innecesarias.
  - Gesto táctil *swipe-to-quote* (deslizar a la derecha) en burbujas de mensaje para citar y responder rápidamente en dispositivos móviles.

- **Eventos Históricos en el Hilo de Conversación (Spec 054) (`crm/`)**:
  - Servicio agregador cronológico en [`crm/src/server/inbox/eventos.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/inbox/eventos.ts) y endpoint `/api/conversations/[id]/eventos`.
  - Píldoras centrales no intrusivas en [`crm/src/components/inbox/message-thread.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/message-thread.tsx) que muestran cambios de etapa en el embudo, pausas de IA, activaciones de piloto automático y transferencias a humanos (incluyendo el motivo por cuota de tokens).

- **Filtros Unificados de Bandeja y Advertencia de Ventana de 24 Horas (Spec 052) (`crm/`)**:
  - Módulo puro en [`crm/src/lib/filtros-bandeja.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/filtros-bandeja.ts) con soporte para filtros por canal, asignación, estado, y conversaciones «Por vencer».
  - Indicador dinámico de cuenta regresiva `Vence en X h` con semáforo ámbar/rojo en las conversaciones próximas a agotar su ventana de respuesta oficial de Meta.
  - Preservación íntegra del selector de líneas telefónicas WhatsApp para inquilinos con múltiples números conectados.

- **Paleta de Comandos Global Ctrl+K y Atajos de Teclado (Spec 055) (`crm/`)**:
  - Centro de control modal accesible [`AtajosGlobales`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/atajos-globales.tsx) invocable con `Ctrl+K` o `Cmd+K` para saltar rápidamente entre Bandeja, Embudo, Contactos, Laboratorio, Citas y Ajustes.
  - Atajos de navegación rápida (`J` / `K` para siguiente/anterior chat, `E` para archivar/resolver, `N` para alternar modo nota interna, y `?` para ver la lista de combinaciones de teclas).

- **Avisos Sonoros, Contador Dinámico en Pestaña y Banda Sin Conexión (Specs 045, 056) (`crm/`)**:
  - Notificaciones sonoras sutiles generadas con Web Audio API (sin descargas de archivos de audio externos) ante mensajes entrantes.
  - Actualización automática del título de la pestaña del navegador con el conteo de mensajes pendientes: `(n) CRM`.
  - Componente [`BandaSinConexion`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/banda-sin-conexion.tsx) que alerta sutilmente en la parte superior si la conexión SSE se interrumpe, reconectando con reintentos exponenciales.

- **Fondo de Chat Estilo WhatsApp y Optimización de Listas (Specs 063, 064) (`crm/`)**:
  - Textura de fondo SVG sutil estilo WhatsApp en [`crm/public/fondo-chat/`](file:///Users/laclavees12345/code/iqissmexico/main/crm/public/fondo-chat/) y clase `.thread-bg` adaptada automáticamente para tema claro y tema oscuro.
  - Índices y utilidades en [`crm/src/lib/lista-compartida.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/lista-compartida.ts) y optimización de consultas en [`crm/src/server/inbox/queries.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/inbox/queries.ts).

### Modificado

- **Homologación de Versión del Paquete CRM**:
  - Actualización de versión a `2.7.0` en [`crm/package.json`](file:///Users/laclavees12345/code/iqissmexico/main/crm/package.json) alineada con el núcleo base de Vocero CRM v2.7.0.
  - Verificación de compilación limpia de TypeScript (`npm run typecheck`: 0 errores) y paso exitoso de suite de pruebas unitarias (13 suites, 100 tests superados).

## [1.19.0] - 2026-11-02

### Añadido

- **Almacenamiento en Nube AWS S3 / Compatible por Organización (`crm/`)**:
  - **Esquema de Base de Datos y Persistencia Cifrada**:
    - Nueva tabla `storage_credentials` con soporte multi-tenant (`organization_id`), campos `endpoint`, `bucket_name`, `region`, `access_key_id` y secreto `secret_access_key` cifrado en reposo con AES-256-GCM ([`crm/src/lib/db/schema.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/db/schema.ts)).
    - Migración DDL generada y aplicada: [`crm/drizzle/0029_silly_ares.sql`](file:///Users/laclavees12345/code/iqissmexico/main/crm/drizzle/0029_silly_ares.sql).
  - **Cliente y Adaptador Híbrido S3**:
    - Cliente SigV4 ligero sin SDK pesado en [`crm/src/lib/storage/objetos.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/storage/objetos.ts).
    - Adaptador multi-tenant en [`crm/src/lib/storage/medios.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/storage/medios.ts) que sube al bucket S3 configurado por la empresa con respaldo y fallback transparente al disco local ante interrupciones de red.
  - **Interfaz de Usuario y Gestión en Configuración**:
    - Nueva pestaña **«Almacenamiento»** en el menú de navegación de ajustes ([`crm/src/components/settings/settings-nav.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/settings/settings-nav.tsx)).
    - Nueva pantalla y cliente en [`crm/src/app/(app)/settings/storage/page.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/%28app%29/settings/storage/page.tsx) y [`crm/src/components/settings/storage-client.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/settings/storage-client.tsx) con interruptor de activación, campos para AWS S3, Cloudflare R2 o MinIO, y botón de validación inmediata con subida y lectura de prueba.

- **Control de Cuotas Mensuales de Tokens de Inteligencia Artificial (`crm/`)**:
  - **Contabilización y Control de Consumo**:
    - Nueva tabla `ai_usage_monthly` para registro mensual estructurado de tokens de entrada (`tokens_in`) y de salida (`tokens_out`) por organización ([`crm/src/lib/db/schema.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/db/schema.ts)).
    - Migración DDL generada y aplicada: [`crm/drizzle/0030_smooth_flatman.sql`](file:///Users/laclavees12345/code/iqissmexico/main/crm/drizzle/0030_smooth_flatman.sql).
    - Servicio [`crm/src/server/ai/quota.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/ai/quota.ts) para verificar cuota mensual y registrar consumos reales extraídos del adaptador LLM.
    - Captura de uso de tokens en `callProvider` ([`crm/src/lib/ai/index.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/ai/index.ts)).
  - **Pausa Automática y Transferencia a Humanos por Cuota**:
    - Pausa automática de IA en el pipeline conversacional ([`crm/src/server/ai/pipeline.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/ai/pipeline.ts)) ante el agotamiento de cuota (`maxTokensIn` o `maxTokensOut`) en planes con IA del sistema, aplicando `handoffReason: "cuota"` y cediendo el turno a asesores humanos sin perder mensajes.
    - Inclusión del nuevo motivo en [`crm/src/components/inbox/contact-panel.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/contact-panel.tsx) y [`crm/src/lib/analytics.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/analytics.ts).
  - **Visualización en Interfaz de Usuario**:
    - Tarjeta interactiva **«Consumo y Cuota Mensual de IA»** en [`crm/src/components/settings/ai-client.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/settings/ai-client.tsx) con barras de progreso de tokens de entrada y salida, semáforo de estado (Activo, Preventivo 80%, Límite alcanzado) y distinción para cuentas con llave privada de OpenRouter.

- **Modo Híbrido de IA y Contexto de Anuncio (`adOrigen`) para Bots Externos**:
  - Enriquecimiento del endpoint [`crm/src/app/api/bot/context/route.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/bot/context/route.ts) con el bloque `adOrigen` (titular, cuerpo, URL de origen y flag de Click-to-WhatsApp) permitiendo que asistentes externos sincronicen el anuncio publicitario de Meta que atrajo al prospecto.
  - Sección visual explicativa del Modo Híbrido y contratos de integración en [`crm/src/components/settings/ai-client.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/settings/ai-client.tsx).

- **Métricas de Retorno de Inversión (ROI) de Ventas con IA (`crm/`)**:
  - Desglose analítico en [`crm/src/server/analytics/sales.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/analytics/sales.ts) y [`crm/src/lib/analytics.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/analytics.ts) clasificando el monto y volumen de tratos ganados asistidos por IA versus tratos cerrados exclusivamente por vendedores humanos.
  - Bloque visual **«Impacto del Asistente IA en Ventas Cerradas»** en [`crm/src/components/results/sales-section.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/results/sales-section.tsx).

- **Conexión Ágil de Redes Sociales (Instagram y Messenger) con Zernio**:
  - Cifrado AES-256-GCM para secretos de webhooks en `instagram_credentials` y `messenger_credentials` con migración [`crm/drizzle/0028_lazy_sir_ram.sql`](file:///Users/laclavees12345/code/iqissmexico/main/crm/drizzle/0028_lazy_sir_ram.sql).
  - Autodescubrimiento de cuentas y registro automático de webhooks en [`crm/src/server/zernio/`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/zernio/).
  - Componente de conexión de 1 clic [`crm/src/components/settings/zernio-connect.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/settings/zernio-connect.tsx) integrado en los clientes de Instagram y Messenger.

- **UX y Accesibilidad en Gestión de Contactos (`crm/`)**:
  - Incorporación del switch accesible `Switch` para «Pausar atención de IA» en alta manual de contacto ([`crm/src/components/contacts/new-contact-dialog.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/contacts/new-contact-dialog.tsx)), edición de contacto ([`crm/src/components/contacts/contacts-client.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/contacts/contacts-client.tsx)) e importación CSV ([`crm/src/components/contacts/import-contacts-dialog.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/contacts/import-contacts-dialog.tsx)).
  - Recepción del parámetro `aiPaused` en [`crm/src/app/api/contacts/route.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/contacts/route.ts).

---

## [1.18.1] - 2026-10-16

### Corregido

- **Resolución Multi-Inquilino de Configuración de IA en Estado del Agente (`crm/`)**:
  - **Consulta Directa a Base de Datos en Endpoint de Estado**: Corrección en [`crm/src/app/api/agent/brain-status/route.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/agent/brain-status/route.ts) para consultar `getOrganizationSettings(session.organizationId)` en paralelo y determinar `aiConfigured` validando `Boolean(orgSettings.aiApiKeyEncrypted) || isAiConfigured(orgSettings)`. Se resuelve la discrepancia donde el backend buscaba la variable de entorno obsoleta `OPENROUTER_API_TOKEN` en lugar de la clave cifrada de la organización en PostgreSQL (`organization_settings.ai_api_key_encrypted`).
  - **Experiencia de Usuario y Limpieza de UI en Tarjeta de Estado**: Actualización en [`crm/src/components/agent/brain-status-card.tsx`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/agent/brain-status-card.tsx) eliminando tecnicismos y referencias a nombres de variables de entorno del sistema (`OPENROUTER_API_TOKEN`) o reinicio de contenedores.
  - **Navegación Asistida**: Incorporación de mensajes claros orientados a negocio y enlace directo a [`crm/src/app/(app)/settings/ai`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/%28app%29/settings/ai) (*"Ajustes > Inteligencia Artificial"*) cuando la organización no cuenta con clave configurada.
  - **Actualización de Contrato de Tipos**: Ajuste en [`crm/src/lib/brain-status.ts`](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/brain-status.ts) para documentar el estado `configured` en función de la clave registrada por organización.

---

## [1.18.0] - 2026-09-29

### Añadido

- **Inyección de Contexto Temporal y Configuración de Zonas Horarias (`crm/`)**:
  - **Esquema de Base de Datos y Persistencia Jerárquica**:
    - Nueva columna `timezone` en `organizationSettings` con valor predeterminado `"America/Mexico_City"` ([crm/src/lib/db/schema.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/db/schema.ts#L614)).
    - Nueva columna opcional `timezone` en `agentProfile` para sobrescritura específica por asistente o sucursal ([crm/src/lib/db/schema.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/db/schema.ts#L644)).
    - Migración DDL generada y registrada en Drizzle Journal: [crm/drizzle/0024_aromatic_hydra.sql](file:///Users/laclavees12345/code/iqissmexico/main/crm/drizzle/0024_aromatic_hydra.sql) y [crm/drizzle/meta/_journal.json](file:///Users/laclavees12345/code/iqissmexico/main/crm/drizzle/meta/_journal.json).
  - **Módulo de Tiempo y Catálogo de Zonas Horarias ([crm/src/lib/time/context.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/time/context.ts))**:
    - Catálogo `COMMON_TIMEZONES` para autocompletado enfocado en México (Centro, Cancún, Pacífico, Noroeste), España (Península/Madrid, Canarias) y Latinoamérica (Bogotá, Lima, Buenos Aires, Santiago, São Paulo, Caracas, Santo Domingo, etc.).
    - Helper determinista `buildTemporalContext` basado en `Intl.DateTimeFormat` (`es-MX`) que genera el bloque formateado con día de la semana capitalizado, fecha completa, hora local en 24h y 12h, y zona horaria IANA.
  - **Inyección Dinámica en System Prompt y Pipeline del Agente**:
    - Integración en `buildAgentSystemPrompt` ([crm/src/server/ai/prompts.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/ai/prompts.ts)) del bloque de fecha y hora local del negocio, permitiendo que el LLM comprenda referencias relativas ("hoy", "mañana"), determine si el negocio está abierto o cerrado y respete días inhábiles.
    - Resolución de zona horaria efectiva en `runAgentTurn` ([crm/src/server/ai/pipeline.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/ai/pipeline.ts#L614)): asistente -> organización -> `"America/Mexico_City"`.
  - **Interfaces de Usuario y Configuración ([crm/src/components/settings/ai-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/settings/ai-client.tsx) y [crm/src/components/agent/agent-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/agent/agent-client.tsx))**:
    - Selector con autocompletado `datalist` en `/settings/ai` para la zona horaria predeterminada de la empresa.
    - Selector en `/agent` para cada asistente con opción de sobrescritura y acción para restablecer a la zona horaria predeterminada de la organización.

- **Transcripción de Audio (STT) y Descripción Visual con IA en Agente Interno (`crm/`)**:
  - **Ampliación del esquema de datos y persistencia**:
    - Nuevas columnas en `organizationSettings`: `aiSttModel` y `aiVisionModel` para configurar modelos especializados de voz e imagen por organización ([crm/src/lib/db/schema.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/db/schema.ts)).
    - Nuevas columnas en `mediaAsset`: `aiTranscript`, `aiDescription` y `aiProcessedAt` para almacenamiento persistente y reutilización sin costo adicional de API ([crm/src/lib/db/schema.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/db/schema.ts)).
    - Migración DDL generada y aplicada con Drizzle: [crm/drizzle/0023_yielding_proteus.sql](file:///Users/laclavees12345/code/iqissmexico/main/crm/drizzle/0023_yielding_proteus.sql).
  - **Servicio de Enriquecimiento Multimedia ([crm/src/server/ai/media-enrichment.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/ai/media-enrichment.ts))**:
    - `enrichAudioMedia`: Transcribe notas de voz y audios mediante `/v1/audio/transcriptions` (OpenAI/Whisper) en español.
    - `enrichImageMedia`: Genera descripciones contextuales de comprobantes, fotos y capturas usando modelos multimodales (Gemini 2.5 Flash).
    - Ejecución desacoplada en segundo plano iniciada durante la ingesta del mensaje ([crm/src/server/inbox/ingest.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/inbox/ingest.ts)), aprovechando la ventana de coalescing (~6s) previa al turno del agente.
  - **Pipeline Inteligente y Manejo Determinista ([crm/src/server/ai/pipeline.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/ai/pipeline.ts))**:
    - Inyección estructurada en el historial del LLM con prefijos claros: `"El usuario envió una nota de voz: [...]"` y `"El usuario envió una imagen: [...]"`.
    - **Mensaje de orientación a texto:** Respuesta automática cordial si el cliente envía multimedia y la organización no tiene modelo configurado o se trata de archivos no soportados.
    - **Escalamiento automático por fallo:** Si la API de STT/Visión falla por timeout, cuota o red, se activa handoff con `handoffReason: "error"` y se notifica al asesor humano mediante el badge correspondiente.
  - **Interfaz de Configuración de Modelos ([crm/src/components/settings/ai-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/settings/ai-client.tsx))**:
    - Selectores con autocompletado datalist de OpenRouter para STT (`openai/whisper-1`) y Visión (`google/gemini-2.5-flash`), con botón de desactivación rápida.
    - Actualización de esquema y controladores en [crm/src/app/api/settings/ai/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/settings/ai/route.ts) y [crm/src/server/settings/service.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/settings/service.ts).
  - **Visualización en Bandeja de Entrada ([crm/src/components/inbox/message-thread.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/message-thread.tsx))**:
    - Renderizado de transcripción de texto debajo del reproductor de audio para lectura inmediata por operadores humanos.

### Corregido

- **Optimización y Corrección de Desbordamiento de Badges en Bandeja de Entrada (`crm/`)**:
  - Resolución del salto de línea y scroll vertical indeseado en las tarjetas de conversación ([crm/src/components/inbox/conversation-list.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/conversation-list.tsx)):
    - **Ocultamiento condicional de cuenta/línea:** Se condicionó el badge de línea de WhatsApp/cuenta a `showLineFilter`, ocultándolo automáticamente cuando la organización o usuario solo opera una sola línea.
    - **Compactación de insignia de Atención Humana:** Transformación del badge de texto en chip circular interactivo con ícono y tooltip explicativo (`title="Atención humana"`).
    - **Compactación de insignia de Anuncio:** Transformación del badge extenso en chip circular interactivo con ícono y tooltip con el titular completo del anuncio o publicación.
    - **Preservación de Etapa:** Mantenimiento intacto del badge de etapa del embudo para lectura rápida sin alterar la visibilidad operativa del lead.

- **Personalización de Identidad Institucional (Favicon y Título) en Acceso a CRM (`crm/`)**:
  - Homologación del favicon oficial copiando el asset vectorial [crm/public/icon.svg](file:///Users/laclavees12345/code/iqissmexico/main/crm/public/icon.svg) y favicon base.
  - Sobreescritura de metadatos estáticos en el layout de autenticación ([crm/src/app/(auth)/layout.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/%28auth%29/layout.tsx)) asignando `title: "IQMX — CRM de WhatsApp"` e `icons: { icon: "/icon.svg" }`, evitando que en páginas públicas sin sesión activa se muestre el branding por defecto ("Vocero") del root layout.

---

## [1.17.0] - 2026-09-28

### Añadido

- **Flujo Integral de Recuperación de Contraseña para el Portal Web (`/portal`)**:
  - Creación y registro de plantilla transaccional oficial en Mailtrap vía API (`UUID: 26d33f0e-d992-4187-a4ab-c0b610ebdda1`) con diseño responsive, marca institucional y variables dinámicas de seguridad (`user_name`, `company`, `reset_url`, `expiry_hours`, `support_email`) configurada en [api/app/config.py](file:///Users/laclavees12345/code/iqissmexico/main/api/app/config.py) y [api/.env](file:///Users/laclavees12345/code/iqissmexico/main/api/.env).
  - Almacenamiento seguro de tokens efímeros en Redis ([api/app/lib/redis_client.py](file:///Users/laclavees12345/code/iqissmexico/main/api/app/lib/redis_client.py)):
    - `save_password_reset_token`: Asigna TTL de 2 horas (7,200 segundos) e invalida atómicamente tokens previos del mismo usuario.
    - `get_user_id_from_password_reset_token`: Permite inspección pasiva en frontend sin consumir el token.
    - `consume_password_reset_token`: Consumo atómico de un solo uso.
  - Endpoints dedicados en la API de autenticación ([api/app/api/portal_auth.py](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/portal_auth.py)):
    - `POST /api/portal/auth/forgot-password`: Endpoint público con protección anti-enumeración de usuarios y encolamiento asíncrono de correos vía Mailtrap.
    - `GET /api/portal/auth/reset-password/preview`: Valida vigencia del token y provee datos de UI con correo enmascarado para mayor seguridad.
    - `POST /api/portal/auth/reset-password`: Valida reglas de seguridad (mínimo 8 caracteres), consume el token en Redis y actualiza el hash de contraseña en la base de datos.
  - Interfaces de usuario en Next.js (`web/`):
    - Página de solicitud ([web/src/app/(customers)/portal/forgot-password/page.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/%28customers%29/portal/forgot-password/page.tsx)): Formulario limpio con validación de correo y pantalla informativa de confirmación.
    - Formulario de nueva contraseña ([web/src/app/(customers)/portal/reset-password/page.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/%28customers%29/portal/reset-password/page.tsx)): Inspección pasiva del enlace, visibilidad de contraseña, validación de coincidencia y feedback de éxito con redirección automática.
    - Enlace de acceso directo y banner de confirmación en Login ([web/src/app/(customers)/portal/login/page.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/%28customers%29/portal/login/page.tsx)): Enlace *"¿Olvidaste tu contraseña?"* y detección del parámetro `?reset=ok` envuelto en boundary `Suspense`.

- **Aprovisionamiento y Restablecimiento Dedicado de Propietario en CRM (`crm/`)**:
  - Servicio dedicado de restablecimiento de contraseña para usuarios con rol propietario (`owner`) ([crm/src/server/provision/reset-password.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/provision/reset-password.ts)).
  - Endpoint de comunicación interna M2M ([crm/src/app/api/provision/reset-owner-password/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/provision/reset-owner-password/route.ts)) protegido con `CRM_PROVISION_SECRET`.
  - Integración en el portal de backend Python ([api/app/api/portal_crm.py](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/portal_crm.py)) para invocar el endpoint dedicado en lugar de reutilizar el flujo de creación inicial.
  - Suite de pruebas unitarias con cobertura completa ([crm/tests/unit/reset-owner-password.test.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/tests/unit/reset-owner-password.test.ts)).

### Corregido

- **Acceso a Rutas Públicas en el Layout del Portal de Clientes**:
  - Inclusión de `/portal/forgot-password` y `/portal/reset-password` en la lista blanca de páginas públicas `isAuthPage` en [web/src/app/(customers)/portal/layout.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/%28customers%29/portal/layout.tsx), resolviendo el ciclo de redirección involuntaria hacia `/portal/login` para usuarios sin sesión activa.

---

## [1.16.0] - 2026-09-25

### Añadido

- **Gestión Multi-Tenant de Bot API Key (`/settings/ai`)**:
  - Implementación de generación, almacenamiento cifrado y regeneración de token de API para agentes y sistemas externos por organización ([crm/src/app/api/settings/bot-api-key/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/settings/bot-api-key/route.ts)).
  - Validación multi-inquilino estricta en el middleware de autenticación del bot ([crm/src/server/bot/auth.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/bot/auth.ts)): cada token identifica de forma única a su organización correspondiente, eliminando cualquier fallback a variables de entorno globales.
  - Actualización de todos los endpoints de integración externa ([crm/src/app/api/bot/](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/bot)) para operar bajo el contexto seguro del inquilino autenticado.

- **Eliminación Sincronizada de Plantillas de WhatsApp**:
  - Endpoint `DELETE /api/templates/[id]` ([crm/src/app/api/templates/[id]/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/templates/%5Bid%5D/route.ts)) con eliminación remota en Meta Graph API (`DELETE /{wabaId}/message_templates?name=...`) y purga local en la base de datos ([crm/src/server/whatsapp/templates.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/whatsapp/templates.ts)).
  - Botón de eliminación directa con diálogo de confirmación y estado de carga en la vista de plantillas ([crm/src/components/settings/templates-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/settings/templates-client.tsx)).

- **Soporte de Pie de Página (Footer) y Botones en Plantillas**:
  - Soporte para componentes `FOOTER` (hasta 60 caracteres) y `BUTTONS` (hasta 3 botones interactivos de tipo Respuesta Rápida y URL externa) en el esquema de base de datos ([crm/src/lib/db/schema.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/db/schema.ts)), contratos de API ([crm/src/lib/types.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/types.ts)) y sincronización con Meta.
  - Constructor dinámico de botones y pie de página en el formulario de creación, y previsualización gráfica fiel estilo burbuja de WhatsApp en tiempo real ([crm/src/components/settings/templates-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/settings/templates-client.tsx)).
  - Migración de base de datos `0022_template_footer_buttons.sql` ([crm/drizzle/0022_template_footer_buttons.sql](file:///Users/laclavees12345/code/iqissmexico/main/crm/drizzle/0022_template_footer_buttons.sql)) y snapshot Drizzle actualizado.

- **Difusión Masiva de Etapa Omnicanal con Plantillas Renderizadas**:
  - Extensión de la difusión en [crm/src/server/broadcasts/stage.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/broadcasts/stage.ts) para abarcar contactos originados en Facebook Messenger e Instagram además de WhatsApp.
  - Renderizado automático del cuerpo de la plantilla con interpolación de variables dinámicas (`{{1}}` $\rightarrow$ Nombre o valor configurado) y envío mediante etiqueta `HUMAN_AGENT` de Meta.
  - Validación y salvaguarda de la ventana de 7 días ([crm/src/server/inbox/window.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/inbox/window.ts)): los contactos de Messenger o Instagram fuera de la ventana se omiten de forma segura (`skipped`) con reporte descriptivo individual en lugar de bloquear el proceso.
  - Soporte de renderizado de plantillas al vuelo en `/inbox` ([crm/src/server/whatsapp/templates.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/whatsapp/templates.ts)): si el operador selecciona un chip de plantilla en un hilo de Messenger o Instagram, se despacha en su formato de texto nativo.
  - Endpoint de bot externo omnicanal ([crm/src/app/api/bot/messages/template/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/bot/messages/template/route.ts)): soporte para disparar plantillas y tickets de pedido a clientes preservando el canal nativo del contacto.

- **Sincronización Bidireccional de Plantillas de WhatsApp**:
  - Enriquecimiento de `syncTemplates` en [crm/src/server/whatsapp/templates.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/whatsapp/templates.ts) para importar plantillas preexistentes o creadas directamente en Meta Business Manager que aún no estaban registradas en la base de datos del CRM.

### Optimizado

- **Filtrado y Purga Automática de Plantillas Demo (`sample_template`)**:
  - En la sincronización de plantillas (`syncTemplates`), se excluyen automáticamente las plantillas de prueba generadas por defecto por Meta en inglés (`sample_template%`) y se purgan registros huérfanos de la base de datos para mantener un catálogo limpio para los operadores ([crm/src/server/whatsapp/templates.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/whatsapp/templates.ts)).

### Corregido

- **Restricción de Unicidad de Plantillas de WhatsApp en PostgreSQL (`42P10`)**:
  - Corrección de discordancia de índice único en [crm/src/lib/db/schema.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/db/schema.ts) sustituyendo la expresión `sql`coalesce(...)`` por la columna directa `t.wabaId`, alineando la sentencia `ON CONFLICT (organization_id, waba_id, name, language)` generada por Drizzle ORM.
  - Creación y registro de migración `0021_template_unique_index_fix.sql` en [crm/drizzle/meta/_journal.json](file:///Users/laclavees12345/code/iqissmexico/main/crm/drizzle/meta/_journal.json) junto con prueba de regresión en [crm/tests/unit/conflict-targets.test.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/tests/unit/conflict-targets.test.ts).

---

## [1.15.0] - 2026-09-19

### Corregido

- **Validación Multi-Tenant de Canales Zernio sin Variables de Entorno Globales**:
  - Corrección de descarte prematuro de eventos de Messenger e Instagram en [crm/src/server/zernio/dispatch.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/zernio/dispatch.ts).
  - La función `processZernioPayload` ahora resuelve el `accountRef` del evento para identificar a la organización propietaria de la cuenta conectada (`getMessengerCredentialsByAccountRef` o `getInstagramCredentialsByAccountRef`) y valida si el canal está activo en la base de datos para ese inquilino con `isChannelEnabledForOrg`.
  - Se eliminó el bloqueo forzado que dependía de la variable de entorno global `CHANNELS` del servidor en producción, permitiendo que las organizaciones con canales activos reciban e ingieran sus mensajes de Facebook/Messenger e Instagram sin requerir variables fijas en el host.

---

## [1.14.0] - 2026-09-19

### Añadido

- **Ventana de Agrupamiento (`agentCoalesceMs`) por Organización en Webhook**:
  - Conexión de `crm.organization_settings.agent_coalesce_ms` al temporizador de debounce del agente ([crm/src/server/ai/pipeline.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/ai/pipeline.ts)).
  - Propagación del identificador de organización desde la ingesta del webhook ([crm/src/server/inbox/ingest.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/inbox/ingest.ts)) y el disparador de turno ([crm/src/server/ai/trigger.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/ai/trigger.ts)).
  - Cada organización ahora ejecuta estrictamente su propio tiempo de espera configurado en `/settings/ai` (ej. 10,000 ms = 10 segundos) antes de que la IA responda, agrupando ráfagas de mensajes del cliente de forma fidedigna y utilizando `AGENT_COALESCE_MS` únicamente como respaldo de seguridad.

### Corregido

- **Aislamiento Multi-Tenant Estricto de Marca y Branding (`/settings/branding`)**:
  - Corrección de fuga cross-tenant en [crm/src/server/branding.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/branding.ts): se eliminó la consulta `LIMIT 1` global que congelaba el branding de la primera organización para todos los demás inquilinos. Ahora se retorna de forma segura `DEFAULT_BRANDING` si no hay organización especificada.
  - Aislamiento de color de acento (`--accent`): inyección explícita del bloque `<style>` con las variables CSS del tenant en [crm/src/app/(app)/layout.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/%28app%29/layout.tsx) y resolución de sesión en SSR dentro de [crm/src/app/layout.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/layout.tsx).
  - Aislamiento de assets de favicon y logo: el endpoint público [crm/src/app/api/branding/favicon/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/branding/favicon/route.ts) y la función `faviconHref` ahora resuelven por parámetro `?org=` o por la sesión activa, evitando servir el archivo de otra organización.
  - Soporte de imagen de marca en interfaz ([crm/src/components/brand-mark.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/brand-mark.tsx)): `BrandTile` y `BrandLogo` ahora renderizan el logotipo subido por la organización en la barra de navegación lateral y móvil.

---

## [1.13.0] - 2026-09-19

### Añadido

- **Contadores Reactivos de Caracteres y Validación Pre-Submit en `/agent`**:
  - Componente `CharacterCount` en tiempo real (`actual / max car.`) en cada campo del formulario de configuración y creación de Asistentes IA ([crm/src/components/agent/agent-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/agent/agent-client.tsx)).
  - Retroalimentación cromática progresiva: color regular, advertencia en ámbar/amarillo a partir del 85% de ocupación, y estado de alerta en rojo destacando los caracteres excedentes si se sobrepasa el límite.
  - Validación en cliente antes del envío: el botón **"Guardar cambios"** se deshabilita automáticamente y muestra un mensaje contextual con el campo que genera el conflicto, evitando envíos con cargas inválidas.
  - Banner de error visual en rojo que expone el detalle exacto devuelto por la API en caso de fallos de validación o del servidor.
- **Placeholders Didácticos y Ejemplos de Configuración**:
  - Pautas y ejemplos estructurados de alto nivel para redactar instrucciones (`[ROL Y OBJETIVO]`, `[PAUTAS DE ATENCIÓN]`, `[LO QUE NUNCA DEBE HACER]`), tono empático y profesional, mensajes de bienvenida y reglas de escalado a humanos en WhatsApp.

### Modificado

- **Ampliación de Límites de Caracteres para Asistentes IA**:
  - Actualización de esquemas Zod `postSchema` y `putSchema` en [crm/src/app/api/agent/profile/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/agent/profile/route.ts):
    - Instrucciones (`instructions`): de 8,000 a **16,000 caracteres** (~3,500 palabras).
    - Reglas de escalado (`escalationRules`): de 4,000 a **8,000 caracteres**.
    - Tono de conversación (`tone`): de 500 a **1,500 caracteres**.
    - Saludo inicial (`greeting`): de 1,000 a **2,000 caracteres**.
    - Descripción interna (`description`): de 300 a **1,000 caracteres**.
    - Nombre del asistente (`name`): de 60 a **100 caracteres**.
  - Transformación de los campos `tone` y `greeting` a componentes `<Textarea>` compactos en [crm/src/components/agent/agent-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/agent/agent-client.tsx) para permitir redacciones multilínea y legibles.

### Corregido

- **Falso Éxito y Pérdida Silenciosa de Datos en el Guardado de Asistentes**:
  - Corrección de `saveAssistant` y `createAssistant` en [crm/src/components/agent/agent-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/agent/agent-client.tsx): se eliminó la asunción ciega de éxito en `fetch`. Ahora se verifica estrictamente `res.ok` y se capturan las respuestas `422/400/500`, evitando que el sistema declare erróneamente *"¡Guardado!"* cuando el backend rechaza la solicitud.

---

## [1.12.0] - 2026-09-19

### Añadido

- **Menú de Navegación Lateral Colapsable y Flotante por Hover (`AppNav`)**:
  - Modo compacto inteligente en escritorio que reduce el ancho reservado de 224px a 68px (`w-[4.25rem]`), liberando 156px para el área de trabajo en la bandeja de entrada, visor de mensajes y paneles de detalle.
  - Expansión flotante fluida al pasar el cursor (*peek on hover* a 224px / `w-56`) con elevación y sombra profunda (`shadow-2xl`), posicionada de forma absoluta sobre el lienzo para garantizar cero desplazamiento acumulado de diseño (CLS = 0).
  - Botón interactivo de fijación/anclaje (Pin / Unpin) con memorización persistente de la preferencia del usuario en `localStorage` (`crm.sidebar.collapsed`).
  - Repliegue automático al hacer clic en un enlace de navegación o al presionar la tecla `Escape`.
  - Preservación intacta del comportamiento táctil y cajón deslizante sobre velo oscuro en dispositivos móviles y tabletas.
  - Archivos: [crm/src/components/app-nav.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/app-nav.tsx) y [crm/src/components/app-shell.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/app-shell.tsx).
- **Sincronización Bidireccional de Nombre Corporativo y Organización**:
  - Sincronización atómica entre la configuración de marca del CRM (`settings/branding`) y las entidades centrales de la plataforma ([crm/src/server/branding.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/branding.ts)), manteniendo alineados simultáneamente `crm.organization.name`, `crm.organization.metadata.branding.name` y `public.customers.company_name`.
  - Capacidad de actualización del nombre corporativo directamente desde el modal de ajustes de inquilinos en el panel administrativo Web ([web/src/app/(admin)/admin/crm/page.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/(admin)/admin/crm/page.tsx)).
  - Endpoints en FastAPI con propagación bidireccional inmediata y resolución resiliente con `COALESCE` para organizaciones existentes: [api/app/api/admin_customers.py](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/admin_customers.py) y [api/app/api/admin_crm.py](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/admin_crm.py).

---

## [1.11.0] - 2026-09-19

### Añadido

- **Suscripción y Diagnóstico de Webhooks en Facebook Messenger (`/settings/messenger`)**:
  - Endpoint dedicado [crm/src/app/api/settings/messenger/subscription/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/settings/messenger/subscription/route.ts) con soporte para:
    - `GET`: Diagnóstico y consulta del estado de suscripción de la aplicación en Graph API (`/subscribed_apps`).
    - `POST`: Suscripción y activación automática de eventos esenciales (`messages`, `messaging_postbacks`, `message_echoes`, `messaging_referrals`, `message_deliveries`, `message_reads`).
  - Botón interactivo de suscripción y comprobación de estado con feedback visual en [crm/src/components/settings/messenger-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/settings/messenger-client.tsx).
- **Procesamiento de Eventos de Entrega y Lectura en Messenger**:
  - Ingesta de `message_deliveries` y `message_reads` en [crm/src/server/messenger/ingest.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/messenger/ingest.ts), actualizando el estado monótono de entrega (`delivered`, `read`) de los mensajes salientes en el CRM, alineado al comportamiento existente de WhatsApp.
- **Soporte de Atribución de Anuncios (`messaging_referrals`) en Messenger e Instagram Direct**:
  - Función unificada de mapeo `mapMetaMessagingReferral` en [crm/src/server/inbox/webhook.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/inbox/webhook.ts) para normalizar datos de anuncios Click-to-Messenger y Click-to-Instagram Direct.
  - Ingesta y registro de atribución tanto en mensajes entrantes como en eventos directos de apertura de hilo (`m.referral`) en [crm/src/server/messenger/ingest.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/messenger/ingest.ts) e [crm/src/server/instagram/ingest.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/instagram/ingest.ts).
  - Presentación contextual de la tarjeta de anuncio en la conversación mediante [crm/src/components/inbox/ad-referral-card.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/ad-referral-card.tsx) indicando el canal correspondiente (*Click-to-WhatsApp*, *Click to Messenger*, *Click to Instagram Direct*).
- **Distintivo y Presentación de Canales en la Bandeja (`/inbox`)**:
  - Carga dinámica multi-canal por organización en [crm/src/app/(app)/inbox/page.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/(app)/inbox/page.tsx) mediante `getOrganizationChannels`.
  - Distintivo visual (`ChannelBadge`) oficial por canal en cada fila de conversación de [crm/src/components/inbox/conversation-list.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/conversation-list.tsx) y filtros superiores automáticos cuando existen múltiples canales o conversaciones multi-plataforma.
  - Distintivo del canal en la cabecera activa del hilo de chat en [crm/src/components/inbox/inbox-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/inbox-client.tsx), con indicación de página de Facebook, usuario de Instagram o línea telefónica receptora.
  - Identificación clara del canal y cuenta conectada en el panel lateral de detalles de [crm/src/components/inbox/contact-panel.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/contact-panel.tsx).

### Modificado

- **Serialización de Conversaciones Multi-Canal**:
  - En [crm/src/server/inbox/queries.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/inbox/queries.ts), `listConversations`, `getConversation` y `serializeConversation` ahora incorporan `accountName` (nombre de página en Messenger o usuario en Instagram) e `identity` del contacto en el DTO `ConversationDto`.
  - Actualización del endpoint `PATCH /api/conversations/[id]` en [crm/src/app/api/conversations/[id]/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/conversations/[id]/route.ts) para preservar `accountName` en las actualizaciones reactivas por SSE.

### Corregido

- **Persistencia y Cambio de Asistente IA para Messenger en `/settings/messenger`**:
  - Se corrigió el flujo de guardado y asignación del asistente IA configurado para Facebook Messenger, asegurando que las conversaciones entrantes adopten de inmediato el asistente seleccionado en la organización.

---

## [1.10.0] - 2026-09-13

### Añadido

- **Soporte Multi-Número y Multi-WABA para Plantillas de WhatsApp**:
  - Migración idempotente en [crm/drizzle/0018_template_multi_number.sql](file:///Users/laclavees12345/code/iqissmexico/main/crm/drizzle/0018_template_multi_number.sql) y [crm/src/lib/db/schema.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/db/schema.ts), agregando `phone_number_id` y `waba_id` a la tabla `template` con índice único multi-WABA por `(organization_id, COALESCE(waba_id, ''), name, language)`.
  - Creación con línea de WhatsApp obligatoria (cero asignaciones por default) en [crm/src/server/whatsapp/templates.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/whatsapp/templates.ts) y [crm/src/app/api/templates/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/templates/route.ts).
  - Sincronización multi-WABA en `syncTemplates` consultando todas las cuentas comerciales activas de la organización o filtrando por línea.
  - Pruebas automatizadas en [crm/tests/unit/templates-multi-number.test.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/tests/unit/templates-multi-number.test.ts).
- **Envío de Plantillas desde Cerebros y Bots Externos (`/api/bot/*`)**:
  - Nuevo endpoint especializado [crm/src/app/api/bot/messages/template/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/bot/messages/template/route.ts) autenticado por `X-API-Key` (validación en tiempo constante).
  - Destino flexible por `conversationId`, `contactId` o directamente por `phone` (dando de alta el contacto y la conversación automáticamente bajo la línea de la plantilla).
  - Identificación amigable por `templateId` (ID interno) o por `templateName` (nombre oficial en Meta, con idioma por defecto `es_MX`).
  - Soporte polimórfico en [crm/src/app/api/bot/messages/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/bot/messages/route.ts) para enviar texto libre o plantillas en el mismo endpoint.
  - Documentación técnica lista para desarrolladores e integradores terceros en [crm/docs/bot-templates-api.md](file:///Users/laclavees12345/code/iqissmexico/main/crm/docs/bot-templates-api.md).
  - Pruebas automatizadas en [crm/tests/unit/bot-template-send.test.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/tests/unit/bot-template-send.test.ts).
- **Acciones Rápidas de Copiado de Identificadores en `/settings/templates`**:
  - Botones dedicados con feedback visual para **Copiar ID** y **Copiar Nombre** en cada tarjeta de plantilla en [crm/src/components/settings/templates-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/settings/templates-client.tsx).
- **Filtro Interactivo por Cuenta de WhatsApp en la Bandeja (`/inbox`)**:
  - Selector rápido tipo pills en la cabecera de la lista en [crm/src/components/inbox/conversation-list.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/conversation-list.tsx), permitiendo filtrar conversaciones entre *"Todas las cuentas"* o líneas específicas (ej. *"ice frut"*, *"iqiss mexico"*).
  - Cada pill incluye el indicador de color determinista y el conteo dinámico de conversaciones en tiempo real.
  - **Control Estricto de Roles y Visibilidad:** El filtro se despliega únicamente cuando el usuario tiene acceso a 2 o más cuentas. Se oculta automáticamente si la organización solo tiene 1 línea o si el usuario es un agente con una sola línea autorizada.
- **Resolución de Líneas Accesibles por Sesión en `GET /api/conversations`**:
  - En [crm/src/app/api/conversations/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/conversations/route.ts), el endpoint consulta las líneas disponibles y entrega el listado seguro `lines: ConversationLineDto[]` cruzando con `getMemberLineAccess` para agentes y `listCredentialsByOrg` para administradores/dueños.
  - DTO `ConversationLineDto` definido en [crm/src/lib/types.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/types.ts).
- **Pruebas Automatizadas de Filtrado y Roles de Bandeja**:
  - Suite de pruebas unitarias en [crm/tests/unit/inbox-lines-filter.test.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/tests/unit/inbox-lines-filter.test.ts) validando el determinismo de la paleta de colores, la regla de visibilidad condicional de roles y el filtrado estricto de conversaciones.

### Modificado

- **Selector Obligatorio de Línea y Filtros en `/settings/templates`**:
  - Integración de selector obligatorio de número en el formulario de creación y filtro dinámico por cuenta en [crm/src/components/settings/templates-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/settings/templates-client.tsx).
  - Visualización del número y etiqueta asociada a cada plantilla en sus tarjetas de detalle, resguardando la privacidad de tokens de Meta.
- **Filtrado Dinámico en Bandeja e Inicio de Conversaciones**:
  - En [crm/src/components/inbox/template-sender.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/template-sender.tsx) y [crm/src/components/inbox/composer.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/composer.tsx), el selector en conversaciones fuera de la ventana de 24 h filtra automáticamente para mostrar solo plantillas aprobadas de la línea activa.
  - En [crm/src/app/api/contacts/[id]/start-conversation/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/contacts/[id]/start-conversation/route.ts) y [crm/src/components/contacts/start-conversation.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/contacts/start-conversation.tsx), la conversación se inicia y asocia automáticamente con el número autorizado de la plantilla elegida, sin pedir redundancias al operador.
- **Diferenciación Visual Inmediata de Cuentas en la Lista de Conversaciones**:
  - Indicador de acento vertical en el margen izquierdo de cada tarjeta de conversación en [crm/src/components/inbox/conversation-list.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/conversation-list.tsx) con el color de la línea correspondiente, facilitando el escaneo visual rápido en organizaciones multi-línea.
  - Estandarización de [crm/src/components/inbox/line-badge.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/line-badge.tsx) con icono telefónico (`Phone`), separando la identidad de la línea respecto a las etapas del pipeline (`Nuevo`, `Cliente`) y etiquetas de atención humana para evitar confusiones.
- **Identificación de Línea Receptora en la Cabecera del Chat Activo**:
  - En [crm/src/components/inbox/inbox-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/inbox/inbox-client.tsx), se incorporó el distintivo de la línea telefónica junto al nombre del contacto para que el operador confirme siempre desde qué cuenta está respondiendo.

### Corregido

- **Envío Erróneo de Plantillas a través de Líneas por Defecto en Instancias Multi-Línea**:
  - En [crm/src/server/whatsapp/templates.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/whatsapp/templates.ts), `sendTemplate` resolvía credenciales siempre de la línea default ignorando el número del hilo; ahora resuelve con precisión por la línea autorizada de la conversación (`conversation.phoneNumberId`).

---

## [1.9.0] - 2026-09-12

### Añadido

- **Reintento Manual de Conversiones Fallidas en `/settings/ads`**:
  - Implementación de la acción de reintento (`retryConversion`) en [crm/src/server/attribution/conversions.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/attribution/conversions.ts) para eventos en estado `failed`.
  - Endpoint dedicado `POST /api/settings/capi/events` en [crm/src/app/api/settings/capi/events/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/settings/capi/events/route.ts) con validación por Zod y autenticación de sesión (`withAuth`).
  - Botón interactivo de *"Reintentar"* con feedback visual de carga por fila en la tabla de *"Actividad reciente"* en [crm/src/components/settings/ads-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/settings/ads-client.tsx).
- **Descubrimiento y Vinculación Automática de Datasets de WhatsApp (`GET /api/settings/capi/waba-dataset`)**:
  - Nuevo endpoint en [crm/src/app/api/settings/capi/waba-dataset/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/settings/capi/waba-dataset/route.ts) que consulta la API de Meta Graph para obtener o vincular el Dataset asociado a cada WhatsApp Business Account (WABA).
  - Función `getOrLinkWabaDataset` en [crm/src/lib/meta/capi.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/meta/capi.ts) con estrategia en dos fases (`GET /{wabaId}/dataset` y respaldo `POST /{wabaId}/dataset`), caché en memoria (TTL: 1 hora) y soporte de `fallbackToken`.
  - Acción *"Detectar de WhatsApp"* en el formulario de configuración de CAPI en [crm/src/components/settings/ads-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/settings/ads-client.tsx).
- **Soporte Multi-WABA y Enrutamiento Dinámico de Conversiones**:
  - Detección de organizaciones multi-línea con diferentes identificadores de WABA en `listCredentialsByOrg`.
  - Tarjeta informativa en la interfaz de `/settings/ads` cuando se detecta más de una cuenta de WhatsApp, desglosando la línea, su WABA ID, su Dataset y el indicador *"Enrutamiento automático"*.

### Modificado

- **Resolución de Datasets y Credenciales en Tiempo de Ejecución**:
  - Enrutamiento dinámico en `emitConversion` y `retryConversion` ([crm/src/server/attribution/conversions.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/attribution/conversions.ts)): resuelve el `wabaId` exacto a partir del `phoneNumberId` de la conversación y obtiene su Dataset correspondiente en lugar de depender únicamente de un ID estático.
  - Mecanismo de respaldo entre tokens: si el token principal falla por permisos del Dataset, reintenta transparentemente con el token de la línea conectada.
- **Rediseño y Ergonomía Visual en *"Actividad reciente"***:
  - Definición de anchos de columna fijos y mínimos (`min-w-[...]`) en [crm/src/components/settings/ads-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/settings/ads-client.tsx) para evitar compresión de encabezados o botones.
  - Alertas formateadas de error y truncamiento controlado (`line-clamp-2` con `title` completo) en los detalles de respuesta de Meta.
- **Diagnóstico Detallado de Errores de Meta Graph API**:
  - En [crm/src/lib/meta/client.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/meta/client.ts), `MetaApiError` ahora extrae y concatena `error_user_msg`, `error_data` y `error_subcode`, facilitando la identificación precisa de fallos como parámetros faltantes o permisos en vez de mensajes genéricos.

### Corregido

- **Error de Dataset Desvinculado de WABA en Organizaciones Multi-Línea (Subcódigo 2804132)**:
  - Solución al error donde un evento con `whatsapp_business_account_id` de una cuenta secundaria era enviado al dataset de la cuenta primaria, permitiendo que cada conversación reporte exclusivamente a su propio Dataset en Meta.
- **Omisión de Parámetros Obligatorios (Divisa y Valor) en Eventos Purchase**:
  - En [crm/src/server/attribution/conversions.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/attribution/conversions.ts), `purchaseCustomData` ahora garantiza que viajen siempre `currency` y `value` para satisfacer el esquema estricto de Meta para compras.
  - Asignación automática de `DEFAULT_CURRENCY` (`"MXN"` desde [crm/src/lib/money.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/money.ts)) cuando el lead no tiene divisa explícita.
  - Asignación automática de `value: 1` cuando el monto del trato no fue capturado o es `<= 0`, previniendo errores de parámetro faltante en Meta.

---

## [1.8.0] - 2026-09-10

### Añadido

- **Encolamiento Cross-Tenant y Protección de Servidor en el Laboratorio (`/lab`)**:
  - Implementación de estado `"queued"` y cálculo dinámico de `queuePosition` en el esquema [crm/src/lib/db/schema.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/lib/db/schema.ts) y motor [crm/src/server/lab/runner.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/lab/runner.ts).
  - Regla de negocio global: el servidor ejecuta **1 benchmark a la vez** para priorizar los recursos en la atención de WhatsApp en tiempo real.
  - Despachador automático FIFO (`processNextQueuedRun`): al finalizar una corrida (exitosa o fallida), el servidor toma automáticamente el siguiente benchmark en cola y lo inicia.
  - Banner interactivo en la interfaz [crm/src/components/lab/lab-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/lab/lab-client.tsx) informando el turno de espera al usuario.
- **Acceso y Visibilidad Condicional al Benchmark de Agenda y Citas (`agenda_flow`)**:
  - Evaluación dinámica de la suscripción y límites de la organización mediante `isAgendaEnabled(organizationId)` de [crm/src/server/agenda/flag.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/agenda/flag.ts).
  - La tarjeta de Pruebas de Agenda y Citas en `/lab` solo se renderiza si el inquilino tiene el módulo de agenda habilitado en sus configuraciones o membresía.
  - Blindaje en endpoints de backend ([/api/lab/runs](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/lab/runs/route.ts), [/api/lab/scenarios](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/lab/scenarios/route.ts) y [/api/lab/scenarios/generate](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/lab/scenarios/generate/route.ts)) rechazando peticiones con código `403` si la agenda está deshabilitada.
- **Guías Contextuales y Tips en Configuración de Asistentes (`/agent`)**:
  - Banner informativo visual en [crm/src/components/agent/agent-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/agent/agent-client.tsx) orientando al usuario sobre la orquestación automática de agenda, catálogo de productos y escalado a humanos.
  - Helper text aclaratorio en el campo de reglas de escalado a humano para prevenir duplicidad de instrucciones en el System Prompt central.
- **Estandarización de Agentes y Skills Multi-Arnés**:
  - Actualización de directrices maestras en [AGENTS.md](file:///Users/laclavees12345/code/iqissmexico/main/AGENTS.md) y [.agents/rules/iqmx-rules.md](file:///Users/laclavees12345/code/iqissmexico/main/.agents/rules/iqmx-rules.md) con el ciclo de vida del CRM multi-tenant, puertos reservados y estándares visuales.
  - Creación de la skill [.agents/skills/crm-developer-flow/SKILL.md](file:///Users/laclavees12345/code/iqissmexico/main/.agents/skills/crm-developer-flow/SKILL.md) para desarrollo, testing unitario, compilación y Docker.
  - Migración y disponibilidad general de las skills [.agents/skills/whatsapp-saas-meta-infra](file:///Users/laclavees12345/code/iqissmexico/main/.agents/skills/whatsapp-saas-meta-infra/SKILL.md) y [.agents/skills/whatsapp-meta-app-review](file:///Users/laclavees12345/code/iqissmexico/main/.agents/skills/whatsapp-meta-app-review/SKILL.md).

### Modificado

- **Concurrencia Controlada (2 en 2) en Simulaciones de Laboratorio**:
  - Procesamiento de personajes en lotes controlados de 2 (`CONCURRENCY_LIMIT = 2`) en [crm/src/server/lab/runner.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/lab/runner.ts), optimizando tiempos de respuesta iniciales y emitiendo progreso en vivo inmediato por SSE.
  - Preservación de la salvaguarda de seguridad inmutable de 10 minutos con `Promise.race` para evitar bloqueos por indisponibilidad de APIs externas.
- **Sanitización Estética de Nombres de Perfiles**:
  - Supresión de prefijos de asistente (`${assistantId}:`) y reemplazo de guiones bajos (`_`) por espacios con capitalización limpia tanto en la API como en las tarjetas de resultados de [crm/src/components/lab/lab-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/lab/lab-client.tsx).
- **Aislamiento Intra-Tenant y Detección de Preguntas sin Configurar**:
  - Restricción estricta de 1 benchmark activo a la vez por inquilino (`RunConflictError`).
  - Rechazo anticipado (`NoConfiguredScenariosError`) si el inquilino no ha personalizado ni generado preguntas, eliminando el uso de datos mock de negocios ajenos.
- **Limpieza de Estado en Modal de Preguntas**:
  - Implementación de `resetFormState()` y sincronización reactiva en [crm/src/components/lab/scenario-editor.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/lab/scenario-editor.tsx) para evitar que persistan preguntas de benchmarks previamente abiertos.

### Corregido

- **Componente Switch de Activación de Asistentes en `/agent`**:
  - Corrección de maquetación en [crm/src/components/agent/agent-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/agent/agent-client.tsx) estandarizando con el patrón shadcn/ui y Tailwind (`inline-flex`, `border-2 border-transparent`, thumb blanco `shadow-md` y traslación matemática `translate-x-0` a `translate-x-5`), eliminando el corte en el borde del switch.
- **Asignación y Visibilidad de Sugerencias de Base de Conocimiento (KB)**:
  - Corrección en la aplicación de sugerencias desde el Laboratorio ([crm/src/components/lab/lab-client.tsx](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/components/lab/lab-client.tsx)): ahora envía explícitamente el `assistantId` evaluado al invocar `POST /api/kb`.
  - Ampliación en las consultas de [crm/src/app/api/kb/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/kb/route.ts) y [crm/src/app/api/kb/size/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/kb/size/route.ts) para incluir entradas globales (`assistantId IS NULL`), garantizando coherencia con el System Prompt del bot y permitiendo que cualquier sugerencia agregada se refleje de inmediato en la interfaz de `/agent`.

---

## [1.7.0] - 2026-09-07

### Añadido

- **Edición Integral de Planes de Membresía (`/admin/products`)**:
  - Modal interactivo para modificar planes existentes: nombre comercial, descripción, precio en MXN, intervalo de facturación (`billing_interval`), visibilidad en catálogo (`is_public`) y estado (`is_active`).
  - El identificador único (`slug`) se presenta protegido en solo lectura para salvaguardar la coherencia de suscripciones activas y webhooks.
  - Soporte en backend: endpoint `PATCH /api/admin/catalog/plans/{plan_id}` ampliado en [api/app/api/admin_catalog.py](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/admin_catalog.py) con soporte para mutar `billing_interval`.
- **Componente Reutilizable `RawJsonEditor` (`RawJsonEditor.tsx`)**:
  - Nuevo componente modular en [web/src/components/admin/RawJsonEditor.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/components/admin/RawJsonEditor.tsx).
  - Incluye botón de auto-formateo instantáneo (*"Dar Formato"* / *Prettify*), área de texto monoespaciada estilo terminal oscuro (`bg-gray-950 text-emerald-400 font-mono`) y banner reactivo con validación de sintaxis JSON.
  - Reutilizado tanto en la creación y edición de planes de `/admin/products` como en el modal de sobreescritura de cuotas en `/admin/crm`.
- **Configuración de `landing_path` en Catálogo de Productos**:
  - Exposición y persistencia de la columna `landing_path` en el backend administrativo (`ProductResponse`, `CreateProductRequest`, `UpdateProductRequest`).
  - Incorporación del input correspondiente en el modal *"Configurar Producto y URLs"* de `/admin/products` para vincular dinámicamente cualquier producto a su landing page pública.
- **Página Dedicada de Catálogo Completo (`/productos`)**:
  - Nueva ruta accesible en [web/src/app/productos/page.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/productos/page.tsx) para consultar el portafolio completo de plataformas SaaS y desarrollos a la medida sin saturar la página de inicio.
  - Sección inferior de asesoría técnica para cotizaciones personalizadas vía WhatsApp Business y acceso directo al portal de clientes.
- **Componente Modular `ProductCatalogGrid` (`ProductCatalogGrid.tsx`)**:
  - Componente adaptable en [web/src/components/landing/ProductCatalogGrid.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/components/landing/ProductCatalogGrid.tsx) con soporte para dos modos de visualización:
    - Modo `carousel`: carrusel horizontal interactivo con tarjetas compactas y flechas de navegación para la Home (`/`).
    - Modo `grid`: cuadrícula de 2 columnas con tarjetas detalladas y botones de acción directos para `/productos`.
  - Detección inteligente de destino: si el producto cuenta con `landing_path`, ofrece acceso a su solución y planes; si es nulo, ofrece botón de cotización por WhatsApp con mensaje prellenado.
- **Sección de Preguntas Frecuentes y Transparencia Comercial (`LandingFaqSection.tsx`)**:
  - Componente en [web/src/components/landing/LandingFaqSection.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/components/landing/LandingFaqSection.tsx) abordando la reapertura de la ventana de 24h, gestión de plantillas oficiales de Meta y esquema transparente de IA con Bring Your Own Key (BYOK).

### Modificado

- **Rediseño Institucional y Neutral de la Página Principal (`/`)**:
  - Reestructuración de [web/src/app/page.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/page.tsx) hacia un enfoque corporativo e institucional para IQISSMexico.
  - Eliminación de secciones estáticas redundantes, consolidando la presentación del portafolio en el nuevo carrusel horizontal dinámico.
  - Tarjetas del carrusel simplificadas sin botones internos para evitar sobrecargar la vista vertical.
  - Botón directo hacia el catálogo completo con texto claro y sin paréntesis: *"Ver todas las soluciones y productos →"*.
  - Incorporación de sección *"Quiénes Somos"* destacando trayectoria (+15 años desde 2008 en Colima) con enlace a `/aboutus`.
  - Canales de contacto directo: WhatsApp oficial (`+52 314 156 0219`), correo (`info@iqissmexico.com`) y enlaces discretos a políticas en el footer.
- **Especialización y Coherencia en Landings del CRM (`/landingpage/crm` y `/landingpage/crm/consultorio`)**:
  - Componente unificado [MembershipPlans.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/components/landing/MembershipPlans.tsx) con cálculo unívoco del badge *"MÁS POPULAR"* (Plan Basic+ para CRM General, Plan Pro para Consultorios).
  - Eliminación de menciones erróneas de citas médicas en CRM general, reservándolas para la landing de salud con aviso de recordatorios automáticos *(Próximamente)*.
  - Tratamiento independiente para el plan de prueba gratuita (Trial).
- **Navegación Global (`Navbar.tsx` y `Footer.tsx`)**:
  - Incorporación del enlace a `/productos` en la barra superior y pie de página.
  - Corrección de la ruta de consultorios hacia `/landingpage/crm/consultorio`.

---

## [1.6.0] - 2026-09-06

### Añadido

- **Catálogo Completo y Estandarización de Automatizaciones (`manage.py`)**:
  - Unificación de todas las tareas cron del sistema bajo la interfaz de comandos de [api/manage.py](file:///Users/laclavees12345/code/iqissmexico/main/api/manage.py), preparadas para su programación en los Schedules de Coolify:
    - `python manage.py subscriptions:cron` (Job 1: Bajas y expiración de suscripciones).
    - `python manage.py subscriptions:alerts` (Job 2: Alertas preventivas inteligentes anti-spam).
    - `python manage.py digest:morning` (Job 3: Resumen ejecutivo matutino a administradores).
    - `python manage.py system:cleanup` (Job 4: Mantenimiento de claves efímeras y purga de BD).
  - Soporte de simulación `--dry-run` transversal en todos los comandos para auditoría previa sin impacto en producción.
- **Trazabilidad de Pagos y Renovaciones Recurrentes (`Payment` / `payments`)**:
  - Modelo `Payment` y migración de base de datos Alembic `d9f1a2b3c4e5_create_payments_table`.
  - Trazabilidad idempotente de pagos de Mercado Pago (`record_subscription_payment`).
  - Renovación de membresías recurrentes sin pérdida de días ni cortes en el servicio (`renewed_active`).
  - Detección y tratamiento de cobros rechazados (`past_due`) con alerta inmediata por Telegram a administradores y correo urgente al cliente.
- **Job 1: Conciliación Diaria y Suspensión de Membresías Vencidas**:
  - Plantilla transaccional oficial en Mailtrap API (`MAILTRAP_TEMPLATE_EXPIRED`, UUID: `03312624-4bca-4944-b63b-f3f39cc5d6b4`, ID: `76187`) con diseño institucional responsivo.
  - Bloque visual de feedback con botón directo a WhatsApp oficial (`5213141560219`) para conocer el motivo de no renovación.
  - Suspensión automática del inquilino en CRM (`crm.organization.status = 'suspended'`) y pausa de bots en WhatsApp.
- **Job 2: Alertas Preventivas Selectivas (Estrategia Anti-Spam)**:
  - Filtro inteligente que omite notificaciones a usuarios con cobro automático activo en Mercado Pago (`mp_preapproval_id`), previniendo spam innecesario.
  - Alerta selectiva a cancelaciones próximas (-3 días), término de Free Trial (-24 horas) y pagos rebotados (`past_due`).
  - Nuevas plantillas oficiales de Mailtrap integradas: `MAILTRAP_TEMPLATE_PAYMENT_FAILED`, `MAILTRAP_TEMPLATE_CANCELLED_EXPIRING` y `MAILTRAP_TEMPLATE_TRIAL_EXPIRING`.
- **Job 3: Resumen Ejecutivo Matutino (Morning Digest)**:
  - Extracción y compilación diaria de métricas de las últimas 24 horas: leads con email validado, pagos y renovaciones cobradas en `payments` (total MXN), cobros rechazados y cuentas suspendidas.
  - Detección anticipada de pruebas gratuitas o cancelaciones que concluyen en las siguientes 24–48 horas.
  - Despacho consolidado en formato Markdown a todos los administradores configurados vía Telegram (`NotificationManager.notify_admins`).
- **Job 4: Limpieza de Claves Efímeras y Mantenimiento de BD/Redis (`system:cleanup`)**:
  - Servicio `maintenance_service.py` para escaneo y purga en Redis de tokens huérfanos, desincronizados o de usuarios ya validados en PostgreSQL (`email_verified_at is not None`).
  - Depuración de eventos históricos en la tabla `events` de PostgreSQL (>30 días para entregados, >60 días para fallidos).
  - Operación silenciosa hacia Telegram generando únicamente logs estructurados de auditoría.
- **Sistema Centralizado de Notificaciones Multi-Canal (`NotificationManager`)**:
  - **Canal Telegram Bot para Administradores (`IQMX Admin` / `TELEGRAM_BOT_TOKEN`)**:
    - Notificación operativa en tiempo real a todos los usuarios con rol `admin` y `telegram_chat_id` configurado cuando un cliente confirma exitosamente su correo electrónico en el portal web.
    - Inclusión estructurada de datos de contacto: ID de usuario/cliente, nombre de contacto, correo electrónico, teléfono y razón social.
    - Despacho desacoplado y asíncrono con `BackgroundTasks` de FastAPI tolerante a fallos para no añadir latencia ni bloquear la experiencia del cliente.
    - Soporte multi-admin dinámico: cada administrador recibe individualmente la alerta sin exponer números o IDs en código duro.
  - **Canal Mailtrap Send API con Plantillas Oficiales**:
    - Soporte nativo para entorno Sandbox y Producción mediante la variable configurable `MAILTRAP_API_URL` (por defecto `https://send.api.mailtrap.io`).
    - Plantilla HTML de bienvenida y verificación de cuenta (`MAILTRAP_TEMPLATE_WELCOME`) con diseño de marca IQISSMexico: logo oficial PNG, paleta institucional navy (`#0f2a4a`), azul (`#2563eb`), contenedor contrastante y pie de página corporativo.
    - Script sincronizador idempotente de plantillas (`api/scripts/sync_mailtrap_templates.py`).
- **Módulo de Perfil Administrativo (`/admin/profile`)**:
  - Nueva página dedicada para que cada administrador gestione sus datos de cuenta y contraseña.
  - Sección interactiva para vincular su **Telegram Chat ID** con guía amigable de 3 pasos para usuarios no técnicos y enlace directo de 1 clic a `@userinfobot`.
  - Botón de prueba inmediata (*"Probar Notificación"*) con retroalimentación visual que envía un mensaje directo a su Telegram para validar la conexión en segundos.
  - Enlace directo a *"Mi Perfil"* incorporado en la barra lateral de navegación y en la tarjeta de sesión de usuario.
- **Gestión Asistida de Telegram en Lista de Usuarios (`/admin/users`)**:
  - Modal de configuración rápida de Telegram para que un administrador pueda asistir a un colega asignando su `telegram_chat_id` con botón de prueba integrado.
  - Validación de seguridad estricta en API: restricción absoluta del `telegram_chat_id` exclusivamente para usuarios con rol `admin` (bloqueo para roles `partner` o `contact`).
- **Gestión de Suscripciones Pendientes de Pago (`pending_payment`) y Autogestión**:
  - **Detección y Visualización en Portal del Cliente**: Detección automática de borradores de suscripción `pending_payment` en Dashboard (`/portal/dashboard`) y Facturación (`/portal/billing`), alertando al cliente de manera destacada con las opciones inmediatas de *"Pagar con Mercado Pago"* o *"Cancelar Solicitud"*.
  - **Reutilización Idempotente de Checkouts**: En `create_checkout_preference`, si el cliente ya cuenta con una suscripción en estado `pending_payment` para el mismo plan, se actualiza y reutiliza el registro existente en lugar de generar registros duplicados o fantasmas.
  - **Persistencia de URL de Checkout Directo**: Almacenamiento seguro del enlace de pago (`init_point` de Mercado Pago) en `custom_features_override.checkout_url` y exposición en `GET /api/portal/subscriptions/my`, permitiendo al usuario reanudar el pago en cualquier momento si abandonó la pasarela.
  - **Descarte Seguro y Depuración**: Endpoint `DELETE /api/portal/subscriptions/{subscription_id}/cancel-pending` (con alias `POST`) con validación de titularidad de cuenta, cancelación del preapproval en Mercado Pago y eliminación del borrador en base de datos para mantener limpio el panel de administración.
- **Resolución Dinámica de Dominio Frontend y Flujo de Agradecimiento de Mercado Pago**:
  - **Resolución Dinámica de Dominio (`PORTAL_BASE_URL`)**:
    - Reutilización de `PORTAL_BASE_URL` en variables de entorno y helper `resolve_frontend_base_url(request, for_external_gateway)`.
    - Detección inteligente mediante encabezados `Origin` / `Referer` con validación de dominios permitidos (`iqissmexico.com`, subdominios, túneles ngrok/cloudflare).
    - Compatibilidad estricta con Mercado Pago: fallback automático a FQDN HTTPS válido en entornos locales donde la pasarela rechaza `localhost` o `testserver` con `400 Bad Request`.
  - **Página de Retorno y Agradecimiento en Frontend (`/portal/checkout/status`)**:
    - Nueva vista pública dedicada con diseño responsivo institucional para recibir al cliente tras su interacción con Mercado Pago.
    - **Agradecimiento y Éxito**: Despliega confirmación de compra ("¡Gracias por tu compra!"), resumen de plan y costo, y cuenta regresiva de 5 segundos con botón directo para redirigir a `/portal/dashboard`.
    - **Pago Pendiente / Interrumpido**: Explicación clara del estado, botón para completar el pago con Mercado Pago si se cerró la ventana (`checkout_url`), o regresar a gestionar desde el panel de control.
    - Endpoint público no confidencial `GET /api/public/checkout/status?sub_id={sub_id}` para consultar el estado del plan sin requerir sesión activa ni exponer datos sensibles.
- **Secuenciamiento en Cola de Suscripciones Programadas (`scheduled` pipeline)**:
  - **Cálculo Encadenado de Fechas**: Al contratar membresías de menor o igual valor (downgrades o renovaciones anticipadas) teniendo una suscripción activa previa u otras programadas en espera, cada nueva suscripción se calcula secuencialmente a partir del término de la última programada (`current_period_end`), garantizando continuidad estricta y eliminando traslapes de fechas.
  - **Protección de Activación Única**: En `activate_due_scheduled_subscriptions`, se valida que la suscripción activa unifique su término y nunca se active más de una suscripción simultáneamente para el mismo cliente y producto al cumplirse el plazo.
  - **Auto-reparación de Colas (`realign_customer_scheduled_queues`)**: Algoritmo de detección y corrección automática de fechas que realinea registros programados preexistentes con fechas idénticas al ser consultados desde el portal (`GET /api/portal/subscriptions/my`).
- **Homologación de Rutas para Webhook de Mercado Pago**:
  - Estandarización a exactamente dos rutas homologadas idénticas a las de WhatsApp:
    - `/api/webhooks/mercadopago` (ruta canónica)
    - `/mercadopago` (ruta simplificada sin prefijo)
  - Ambas rutas operan con el mismo controlador y soportan cobros recurrentes (`authorized_payment`) y altas de suscripción (`preapproval`).
- **Resolución Dinámica de URL en Checkout de Planes Gratuitos (`/admin/subscriptions`)**:
  - Reemplazo de la URL fija de producción en el flujo de asignación manual de planes gratuitos por la URL dinámica resuelta (`f"{frontend_base}/portal/dashboard?plan=free_activated"`), garantizando redirecciones correctas en entornos de desarrollo, staging o túneles de prueba.
- **Suite de Pruebas Automatizadas**:
  - Nuevas suites de pruebas en `test_notifications.py`, `test_email_verification.py`, `test_payments.py`, `test_maintenance.py`, `test_webhooks.py` y `test_subscription_conflicts.py`.
  - 82/82 pruebas unitarias aprobadas al 100% en contenedor Docker.

### Cambiado

- **Optimización de Notificaciones en Job 1**:
  - Eliminado el envío de alertas individuales a Telegram en la madrugada por cada usuario expirado, consolidando el total de bajas operativas en el reporte matutino del Job 3 para mantener silencioso el canal administrativo fuera de horario laboral.
- **Optimización de Acciones y Layout en Panel Administrativo (`/admin`)**:
  - **Barra Lateral Fija (Sticky Viewport)**: Corrección del navbar/sidebar en `admin/layout.tsx` para permanecer anclado al viewport (`h-screen`, `overflow-hidden`) con desplazamiento vertical independiente en el área principal de contenido (`overflow-y-auto`), evitando que el menú crezca o se estire cuando hay tablas extensas.
  - **Columna de Acciones Compacta en `/admin/users`**: Reemplazo de botones voluminosos por botones tipo píldora compactos y armónicos (`✕ / + Cliente` y `+ / ✈️ Telegram`), permitiendo la convivencia limpia de múltiples acciones sin provocar desplazamiento horizontal.
- **Experiencia de Usuario en Formularios de Inicio de Sesión (`/admin/login` y `/portal/login`)**:
  - Soporte nativo de envío de formulario al presionar la tecla `Enter` en el campo de contraseña en ambos portales.
  - Corrección del botón de acción en `/portal/login` a `type="submit"` y adición de escuchador `onKeyDown` explícito en los campos de contraseña para garantizar el despacho inmediato.
- **Claridad Visual en Fechas de Inicio de Membresías Programadas (`/portal/billing` y `/portal/dashboard`)**:
  - Implementación del formateador inteligente `formatScheduledDate`: cuando la fecha técnica de inicio en base de datos coincide con el límite de la medianoche previa (`23:59:59`), el portal presenta el día natural exacto en que entra en vigor para el cliente (ej. *"Inicia el: 8 de noviembre"* en lugar de repetir *"7 de noviembre"*), eliminando dudas visuales y consultas de soporte.
- **Acceso Público a Verificación de Correo (`/portal/verify-email`)**:
  - Corrección de la guardia de autenticación en `portal/layout.tsx` para incluir `/portal/verify-email` como ruta de acceso público y onboarding sin sesión requerida.
  - Eliminación de redirecciones erróneas y parpadeos al iniciar sesión, permitiendo que cualquier usuario verifique su cuenta con un solo clic desde cualquier dispositivo, navegador o ventana de incógnito.

---

## [1.5.0] - 2026-09-05

### Añadido

- **Gestión y Edición de Clientes Corporativos por Soporte Técnico (`/admin/customers`)**:
  - Endpoint `PUT /api/admin/customers/{customer_id}` (con alias `PATCH`): permite al equipo de soporte técnico editar la información integral del cliente corporativo (`company_name`, `contact_name`, `phone`, `tax_id`, `email`, `is_active`).
  - Validación de unicidad de correo: comprobación previa en la tabla `User` antes de la mutación en base de datos, retornando `409 Conflict` estructurado en caso de coincidencia para evitar fallos de integridad referencial.
  - Transacción atómica: actualización coordinada de los datos del cliente en `Customer` y de las credenciales de acceso en `User`.
  - Regla de negocio de suspensión (`is_active = False`): bloqueo inmediato y estricto en `/portal/login` (`403 Forbidden`) y revocación en tiempo real en `/api/portal/*` mediante `get_current_customer`. Se preserva la total independencia operativa del cliente en el CRM u otros servicios satélite si mantiene suscripciones o inquilinos activos.
  - Modal de edición intuitivo en frontend: interfaz limpia sin textos redundantes entre paréntesis, con inputs para todos los datos de contacto y selector de estado (Activo / Suspendido) acompañado de banner informativo sobre el alcance del bloqueo.
- **Editor Raw JSON y Limpieza Visual en Modal de Ajuste de Beneficios (`/admin/crm`)**:
  - Selector de vistas por pestañas: alternancia entre *Formulario Asistido* y *Editor JSON Raw* para permitir la gestión de configuraciones avanzadas o parámetros no contemplados en el formulario estándar.
  - Editor monospace con botón de autoformateo (*Dar Formato*, 2 espacios de indentación) y validación sintáctica JSON en tiempo real sin pérdida de estado.
  - Sincronización bidireccional inteligente: preservación de claves y valores personalizados al conmutar de vista o despachar al backend.
  - Extensibilidad en backend y CRM: soporte de `extra="allow"` en Pydantic (`OverrideLimitsRequest`) y `.passthrough()` en esquemas Zod del CRM, almacenando atributos dinámicos en la columna JSONB `extra` de `crm.organization_settings`.

### Cambiado

- **Optimización Visual y Rediseño de la Tabla de Clientes (`/admin/customers`)**:
  - Remoción de columnas innecesarias: eliminación de la columna redundante *Líneas WA* y de la columna *ID Cliente* que se cortaba al extremo derecho de la pantalla.
  - Integración del ID de cliente: incorporación sutil y estilizada del identificador (`#ID`) como badge compacto junto a la razón social de la empresa.
  - Mejora de espaciado y jerarquía: mayor holgura horizontal en *Empresa y Contacto* y *Correo y Teléfono*, estados explícitos para teléfonos ausentes y formato amigable en la columna de origen (*Registro Web*, *Alta Manual*).
  - Contenedor con desplazamiento horizontal suave (`overflow-x-auto`) y balance natural en 6 columnas principales para evitar saturación visual o truncamientos en cualquier resolución.
- **Limpieza de Flujos de Números WABA Propios (`/admin/crm`)**:
  - Retiro de componentes visuales y estados para el registro manual de números propios en el modal de vinculación WABA, consolidando el onboarding a través del flujo oficial de Embedded Signup.
  - Depuración de endpoints y eliminación de variables de entorno obsoletas de tokens de usuario, minimizando la superficie de exposición y riesgo de seguridad.

---

## [1.4.0] - 2026-09-04

### Añadido

- **Edición Manual de Periodos, Estados y Badges Cromáticos en Membresías (`/admin/subscriptions`)**:
  - Endpoint `PATCH /api/admin/subscriptions/{subscription_id}`: permite al administrador ajustar el estado (`trial`, `active`, `past_due`, `paused`, `cancelled`) y el rango de fechas de inicio y fin del periodo (`current_period_start` y `current_period_end`).
  - Sincronización automática de acceso CRM: si la suscripción tiene un inquilino asociado (`external_tenant_id`), el cambio de estado se propaga inmediatamente a `crm.organization.status` (`active`, `trial`, `suspended`, `cancelled`).
  - Sistema de colores semánticos por estado en la tabla: verde esmeralda para *Activa*, azul cielo para *Prueba*, ámbar para *Atrasada*, morado para *Pausada* y rojo para *Cancelada*.
  - Modal interactivo de edición con campos de fecha nativos, selectores intuitivos y retroalimentación inmediata sin recarga de página.
- **Base de Conocimiento Aislada por Asistente IA (`crm.kb_entry`)**:
  - Separación multi-asistente a nivel de base de datos: adición de la columna `assistant_id` con clave foránea a `crm.agent_profile(id)` e índice `kb_assistant_idx`.
  - Migración SQL preservativa (`0015_kb_entry_assistant.sql`): asocia automáticamente entradas huérfanas existentes al asistente conversacional predeterminado de cada organización, garantizando cero pérdida de información ya cargada.
  - Endpoints `/api/kb` y `/api/kb/size`: soporte para el parámetro de consulta `?assistantId=...` para listar, computar métricas de caracteres e insertar conocimiento exclusivamente asignado al asistente en edición.
  - Interfaz de Gestión (`/agent`): al alternar entre asistentes en el selector, el panel actualiza dinámicamente el título contextual (*Base de Conocimiento · {Nombre}*), sus entradas asociadas y el conteo de volumen.
  - Pipeline LLM (`pipeline.ts`): inyección estricta en el System Prompt de la base de conocimiento exclusiva del asistente conversacional asignado a la línea telefónica receptora, evitando cruces de información entre múltiples negocios/marcas de una misma organización.
- **Identificación Visual de Líneas Telefónicas en Bandeja de Entrada (`/inbox`)**:
  - Componente determinista `LineBadge`: asigna colores armónicos y contrastantes (esmeralda, índigo, ámbar, púrpura, cielo, rosa, teal) basados en el identificador o nombre de la línea receptora.
  - Lista de Conversaciones (`conversation-list.tsx`): renderizado de una insignia de color con el nombre comercial asignado a la línea (ej. `ice frut`, `iqiss mexico`) en cada tarjeta de chat.
  - Panel de Detalles de Contacto (`contact-panel.tsx`): visualización de la insignia y nombre de la línea junto al número de teléfono formateado en la sección "Línea receptora".
- **Diagnóstico y Trazabilidad en Pipeline de Respuestas IA**:
  - Corrección en la llamada `chatJson` de `pipeline.ts` pasando `{ organizationId }` para asegurar la lectura de la API Key de OpenRouter configurada en la BD por organización.
  - Inclusión de registros estructurados (`console.log`, `console.warn`, `console.error`) para monitorear en tiempo real la resolución de líneas, asistentes y generación de respuestas del bot.
- **Indicador de Fortaleza y Validación de Contraseñas en Registro de Clientes (`/portal/register`)**:
  - Medidor de seguridad dinámico en tiempo real con barra de progreso de 4 niveles cromáticos (*Débil*, *Regular*, *Buena*, *Segura*).
  - Checklist interactivo con validación instantánea de 4 criterios obligatorios: mínimo 8 caracteres, al menos 1 mayúscula, al menos 1 minúscula y al menos 1 número.
  - Bloqueo preventivo del botón de envío en frontend hasta que la contraseña cumpla los 4 criterios de seguridad.
  - Validación espejo en backend mediante validador estricto Pydantic (`validate_password_strength`) en `CustomerRegisterRequest` (`portal_auth.py`), rechazando con `HTTP 422` contraseñas no conformes.
  - Preservación de la experiencia de login en `/portal/login` sin alterar el ingreso habitual de los usuarios.
- **Gestión Multi-rol y Concesión de Acceso a Clientes desde Usuarios del Sistema (`/admin/users`)**:
  - Soporte multi-rol en la API Central: extensión de `SystemUserResponse` con campos `roles: List[str]`, `has_customer_role: bool` y `customer_id`.
  - Nuevo endpoint `PUT /api/admin/users/{user_id}/customer-role`: permite a un administrador conceder acceso al Portal de Clientes a cualquier usuario interno (admin, partner, contact), creando o reactivando su perfil de `Customer` y sus credenciales de webhook con sus mismas credenciales de inicio de sesión.
  - Nuevo endpoint `DELETE /api/admin/users/{user_id}/customer-role`: revoca el rol de cliente y desactiva el perfil empresarial (`is_active = False`) preservando el historial de membresías, transacciones e integridad referencial sin eliminar datos.
  - Actualización de `/admin/users` en frontend:
    - Badges visuales independientes por cada rol asignado (*Admin*, *Partner*, *Contacto*, *Cliente*).
    - Botón contextual interactivo por fila: `+ Acceso Cliente` (abre modal para capturar razón social, contacto, teléfono y RFC) y `✕ Revocar Cliente` (abre modal de confirmación con detalle preventivo).
- **Integración y Normalización de Pruebas con Mercado Pago Suscripciones**:
  - Control de entorno desacoplado mediante la variable `ENVIRONMENT`: en entornos que no sean producción (`ENVIRONMENT != "production"`), se activa el modo de pruebas permitiendo sustituir el pagador por un usuario de pruebas oficial de Mercado Pago sin afectar la base de datos de clientes local.
  - Normalizador inteligente de cuentas de prueba (`mercadopago_resolved_test_payer_email`): convierte automáticamente tanto nicknames o IDs numéricos (`TESTUSER1968490994194015693`) como correos directos al formato oficial exigido por la API de Mercado Pago (`test_user_...xyz@testuser.com`), evitando el error `400 Both payer and collector must be real or test users`.
  - Mensajes de diagnóstico pedagógicos en la API ante respuestas no exitosas de la pasarela.
- **Componente Centralizado y Escalable de Autenticación y Carga (`AuthGuard.tsx`)**:
  - Creación de [AuthGuard.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/components/AuthGuard.tsx), centralizando la lógica de verificación de sesión, endpoints de validación (`/api/admin/auth/me`, `/api/portal/auth/me`), limpieza automática de tokens caducados y redirección contextual (incluyendo intención de checkout pendiente `getCheckoutIntent()`).
  - Provisión de subcomponentes modulares:
    - `<GuestGuard>`: Protege rutas de solo visitantes (login y registro tanto de admin como de cliente), encapsulando la comprobación y evitando renderizado innecesario o duplicación de estados locales.
    - `<AuthRedirect>`: Despachador para rutas raíz (`/admin` y `/portal`), dirigiendo transparentemente al usuario a su dashboard o al login correspondiente.
    - `<FullScreenLoader>`: Componente visual unificado para pantallas de carga a pantalla completa con spinner animado y mensaje configurable.
  - Refactorización y eliminación de código duplicado en:
    - [portal/page.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/%28customers%29/portal/page.tsx)
    - [portal/login/page.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/%28customers%29/portal/login/page.tsx)
    - [portal/register/page.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/%28customers%29/portal/register/page.tsx)
    - [admin/page.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/%28admin%29/admin/page.tsx)
    - [admin/login/page.tsx](file:///Users/laclavees12345/code/iqissmexico/main/web/src/app/%28admin%29/admin/login/page.tsx)
- **Validación M2M Centralizada mediante Introspección (Single Source of Truth)**:
  - Creación del endpoint [internal_products.py](file:///Users/laclavees12345/code/iqissmexico/main/api/app/api/internal_products.py) (`POST /api/internal/products/verify-secret`) en la API Central para permitir que los microservicios satélite (como el CRM) validen en tiempo real si un token M2M recibido es legítimo.
  - Soporte nativo paraPeriodo de Gracia: la API valida tanto la clave activa (`Product.api_secret_encrypted` o variable de entorno) como la clave anterior (`Product.api_secret_previous`) mediante comparaciones seguras timing-safe (`secrets.compare_digest`).
  - Creación del helper reutilizable [api-verifier.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/provision/api-verifier.ts) en el microservicio CRM con caché en memoria (TTL 30s) y fallback local secundario.
  - Desacoplamiento total del CRM: el CRM ya no depende de tener llaves maestras estáticas duplicadas en sus archivos `.env`; consulta directamente a la API central.
  - Integración en `authenticateProvisionRequest` ([auth.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/server/provision/auth.ts)) y `resolveAuthorizedOrg` ([provision/route.ts](file:///Users/laclavees12345/code/iqissmexico/main/crm/src/app/api/settings/whatsapp/provision/route.ts)).
  - Pruebas unitarias añadidas en `test_provisioning.py` (47/47 tests OK) y pruebas E2E en vivo validadas con códigos `401 Unauthorized` ante tokens falsos y `201 Created` ante tokens legítimos.
- **Comando CLI de Inicialización de Catálogo**:
  - Incorporación del comando `catalog:seed` en `manage.py` de la API para desplegar de forma automatizada productos y membresías base en entornos locales o de producción.
- **Comando CLI de Rotación Automatizada de Llaves M2M (`security:rotate-keys`)**:
  - Nuevo comando en [manage.py](file:///Users/laclavees12345/code/iqissmexico/main/api/manage.py) respaldado por [rotate_m2m_keys.py](file:///Users/laclavees12345/code/iqissmexico/main/api/scripts/rotate_m2m_keys.py) para tareas programadas (Coolify Cron `10 0 * * *` a las 00:10 horas).
  - Rota las claves secretas de todos los productos en la base de datos generando llaves criptográficas de 256 bits (`secrets.token_hex(32)`), cifrándolas con AES-256-GCM y aplicando automáticamente el periodo de gracia en `api_secret_previous` para evitar interrupciones de servicio. Admite `--slug <producto>` y flag `--dry-run`.

## [1.3.0] - 2026-09-03

### Añadido

- **Vinculación Directa de Cuentas WABA Propias (Tech Provider / System User Token)**:
  - Soporte nativo para cuentas empresariales propias ("Owned WABA") mediante token permanente de Usuario del Sistema configurado de forma segura en el backend (`META_SYSTEM_USER_TOKEN` y `META_BUSINESS_ID`).
  - Cero exposición de credenciales: el token reside exclusivamente en el entorno del servidor API y jamás viaja por red ni se manipula en formularios web del frontend.
  - Montaje de volumen seguro `./api/.env:/app/.env:ro` en el contenedor `api` de Docker Compose para persistencia y lectura en tiempo real por Pydantic, garantizando disponibilidad inmediata tras reinicios.
- **Detección Automatizada en Meta Graph API v26.0**:
  - Endpoint `GET /api/admin/crm/waba-accounts`: Consulta y lista automática de cuentas empresariales WABA del Business Manager de Meta (*ice frut*, *Diana Iqmx*, etc.).
  - Endpoint `GET /api/admin/crm/waba-accounts/{waba_id}/phone-numbers`: Consulta y detección en tiempo real de líneas telefónicas con estado operativo (`CONNECTED`), calidad de línea (`GREEN`) y plataforma (`CLOUD_API`).
  - Endpoint `POST /api/admin/crm/connect-waba-number`: Ejecuta la suscripción de la WABA en Meta (`POST /{waba_id}/subscribed_apps`), cifra el token en `public.whatsapp_numbers` con AES-256-GCM y despacha el aprovisionamiento M2M directo al CRM asignando el `organizationId` correspondiente.
- **Validación Estricta de Unicidad de Líneas entre Clientes e Inquilinos**:
  - Protección preventiva en API Central (`admin_crm.py` y `portal_whatsapp.py`) contra duplicación de `phone_number_id` y coincidencias de dígitos telefónicos normalizados (`display_phone_number`).
  - Rechazo con código `HTTP 409 Conflict` e identificación explícita de la empresa si se intenta registrar una línea que ya pertenece a otro cliente, garantizando la privacidad y el enrutamiento correcto de webhooks.
- **Rediseño Ergonómico de la Tabla de Gestión CRM (`/admin/crm`)**:
  - Consolidación de 9 columnas desbordadas a 5 columnas estratégicas: *Organización y Cliente*, *Plan y Capacidad*, *Servicios (IA y Módulos)*, *Estado* y *Acciones M2M*.
  - Acciones con espaciado holgado y botones claros (`+ Línea`, `Sync`, `Ajustar Límites`, `Suspender/Activar`) visibles sin scroll horizontal forzado.
- **Búsqueda y Paginación Escalable**:
  - Filtro reactivo en tiempo real por nombre de organización, ID de inquilino, cliente corporativo o correo electrónico.
  - Selector de tamaño de página (10, 25, 50 registros) y controles de navegación de página (*Anterior / Siguiente*).
- **Asignación Contextual Automática en Modal**:
  - Detección automática del inquilino destino al pulsar `+ Línea` desde su fila correspondiente en la tabla, bloqueando la selección e identificando la organización con una tarjeta visual para eliminar selecciones redundantes.
- **Descentralización de Inteligencia Artificial Multi-tenant (OpenRouter)**:
  - Cada organización ahora gestiona sus propias credenciales de Inteligencia Artificial desde el microservicio CRM en `/settings/ai`.
  - Cifrado en reposo AES-256-GCM para la API Key de OpenRouter (`ai_api_key_encrypted`), garantizando que las credenciales nunca viajen en texto plano al navegador.
  - Soporte de modelo conversacional principal y modelo evaluador/juez (`aiJudgeModel`) para las evaluaciones automatizadas del Laboratorio.
  - Base URL editable (con valor predeterminado `https://openrouter.ai/api`) y ventana de agrupación de mensajes entrantes (`agentCoalesceMs`).
  - Endpoint de prueba en dos pasos (`POST /api/settings/ai/test`): valida la clave de API contra `/v1/auth/key` y realiza una prueba en vivo con reporte de latencia y detección precisa de saturación (Rate Limit 429).
- **Catálogo Dinámico de Modelos de OpenRouter**:
  - Endpoints con caché en memoria en CRM (`/api/settings/ai/models`) y en la API Central (`/api/admin/crm/ai-models`) conectados a la API oficial de OpenRouter.
  - Autocompletador interactivo (`datalist`) en CRM y Portal de Administración Central que permite buscar entre más de 420 modelos o escribir manualmente cualquier identificador.
  - Accesos directos y precarga por defecto de modelos gratuitos de OpenRouter (sin costo por token) como `minimax/minimax-m2.7:free` y `liquid/lfm-2.5-2.6b:free`.
- **Supervisión y Asistencia Administrativa Centralizada (`/admin/crm`)**:
  - Extensión del pipeline M2M (`PATCH /api/admin/crm/tenants/{org_id}/override` hacia `PATCH /api/provision/tenant/{id}/features`) para permitir que el administrador asista o configure las credenciales de IA de cualquier cliente sin endpoints paralelos.
  - Normalizador automático de nomenclatura en el CRM (`toCamel`), aceptando indistintamente cargas útiles en `snake_case` o `camelCase`.
  - Nueva columna de estado de Inteligencia Artificial en la tabla de organizaciones y controles en el modal de ajustes manuales.
- **Laboratorio Desacoplado**:
  - `judgeCase` y el pipeline del agente ahora resuelven dinámicamente las credenciales y modelos directamente desde la base de datos por `organizationId`.

### Modificado

- **Alineación de Fuente Única de Verdad en el CRM**:
  - Sustitución del formulario manual desalineado en `/settings/whatsapp` por una guía informativa orientativa hacia el Portal Central, garantizando que toda línea cuente con webhooks suscritos en Meta.
- **Corrección de Estilos en Switch de Atención con IA (`whatsapp-wizard.tsx`)**:
  - Reemplazo de clases CSS inexistentes (`bg-knob`) por el diseño estándar de Tailwind CSS (`bg-white shadow-sm` y `bg-primary`), resolviendo la distorsión visual del selector de activación de IA.
- **Limpieza de Variables de Entorno Globales**:
  - Eliminadas las dependencias globales `OPENROUTER_API_TOKEN` y `OPENROUTER_MODEL` de `crm/.env`, logrando un desacoplamiento multi-tenant completo.
- **Red de Comunicación M2M en Docker**:
  - Priorización de `settings.CRM_SERVICE_URL` (`http://crm:3000`) para llamadas de backend a backend, resolviendo conflictos de resolución cuando la URL pública de navegación apunta a `localhost`.
- **Refinamiento de Textos y UI**:
  - Eliminación de paréntesis innecesarios en menciones de OpenRouter en el CRM y en el Panel Web de Administración.
  - Actualización del mapa de arquitectura y comandos en `README.md`.

### Eliminado

- **Microservicio Legado de Chatbot**:
  - Eliminación completa del contenedor y directorio `chatbot/` (LangGraph) en favor de la arquitectura unificada y autónoma provista por el CRM.
  - Retiro de la definición del servicio `chatbot` en `docker-compose.yml` y de sus dependencias en `requirements-dev.txt`.
  - Desregistro del enrutador de chatbot en la API Central (`api/app/main.py`).

---

## [1.1.0] - 2026-09-02

### Añadido

- **Portal de Clientes WhatsApp**:
  - Registro de clientes (`/portal/register`) con captura de datos fiscales, contacto y consentimiento legal explícito del Aviso de Privacidad y Términos de Servicio.
  - Autenticación y control de acceso (`/portal/login`) mediante JWT seguro almacenado en sesión local.
  - Panel de Control modular (`/portal/dashboard`) estructurado en 5 componentes autónomos:
    - `DashboardHeader`: Identidad corporativa y métricas de conexión.
    - `FeedbackAlert`: Notificaciones y avisos de estado.
    - `WhatsAppAccountsSection`: Gestión de líneas comerciales oficiales.
    - `WebhookConfigSection`: Enlace de conexión al CRM del cliente, gestión de clave secreta y pruebas de conectividad en tiempo real.
    - `DeliveryDiagnosticSection`: Monitoreo y auditoría de sincronización de eventos.
    - `PortalLoader`: Componente global para estados de carga y transiciones de pantalla completa.
- **Onboarding de WhatsApp Meta (Coexistencia)**:
  - Integración completa con Meta Embedded Signup sobre Meta Graph API y Facebook SDK `v26.0`.
  - Soporte de coexistencia para que el cliente continúe usando la aplicación de WhatsApp Business en su celular en paralelo con la API.
  - Mecanismo dual de autenticación: ejecución nativa con `FB.login` sobre HTTPS y ventana emergente directa oficial OAuth `v26.0` como respaldo.
- **Gateway Despachador de Webhooks a CRMs Externos**:
  - Recepción unificada de eventos de WhatsApp con soporte de doble ruta para máxima compatibilidad: `/api/webhooks/whatsapp` y ruta directa `/whatsapp`.
  - Identificación automática de clientes por número telefónico (`phone_number_id`).
  - Almacenamiento persistente en base de datos (`events`) para depuración y trazabilidad.
  - Soporte de clave secreta flexible: editable manualmente por el usuario, generable aleatoriamente desde la interfaz, u opcional (vacía) para pruebas de integración rápidas sin firma criptográfica.
  - Firma condicional HMAC-SHA256 (`X-Signature: sha256=...`) y cabecera estándar `Authorization: Bearer <token>` cuando se define una clave secreta.
  - Handshake de verificación de Webhooks con método GET estilo Meta (`hub.mode=subscribe`, `hub.challenge`, `hub.verify_token`) en el botón "Probar Conexión", con fallback a POST.
  - Prefijo visual descriptivo `POST` en el campo de dirección web del portal de clientes.
  - Despacho asíncrono hacia la URL del CRM del cliente con firmas criptográficas `X-Signature: sha256=...`.
  - Política de reintentos automáticos ante errores 4xx o 5xx en intervalos escalonados de 15, 30 y 60 segundos (máximo 3 intentos).
  - Marcado automático de estado como `sent` cuando el cliente no tiene una URL configurada.
- **Modelos de Datos y Base de Datos**:
  - Modelo `Customer` vinculado a la tabla `User`.
  - Tabla pivote `user_has_role` y tabla `Role` con soporte de roles granulares (`customer`, `admin`, etc.).
  - Modelo `WhatsAppNumber` para el inventario de líneas vinculadas y tokens cifrados.
  - Modelo `CustomerWebhook` para registrar la URL de destino, clave secreta y métricas de entrega.
  - **Sistema de Migraciones con Alembic**:
    - Inicialización de `alembic` integrado con `settings.db_url` y `Base.metadata`.
    - Primera migración versionada (`3cc3ae5bc5c3_create_portal_models_and_events_tracking.py`) para crear tablas del portal y extender la tabla `events` de forma segura.
    - Soporte de ejecución automatizada mediante post-deploy en Coolify (`alembic upgrade head`).
- **Suite de Pruebas Automatizadas del Backend**:
  - 14 pruebas unitarias y de integración en `api/tests/`: criptografía AES-GCM, HMAC-SHA256, validador anti-SSRF, registro y login del portal, handshake de Meta y flujo de entrega de webhooks.

### Modificado

- **Unificación de Servicios Webhook y API**:
  - Integración completa de las rutas del Webhook de WhatsApp dentro de la API Central de FastAPI en el puerto 8000, reduciendo el consumo de memoria y la latencia inter-servicios.
- **Arquitectura de Proxy Rewrites en Next.js**:
  - Configuración de `rewrites` en `next.config.ts` para reenviar internamente `/api/:path*` al contenedor de FastAPI (`http://api:8000`).
  - Conversión de peticiones del frontend a rutas relativas (`/api/...`), eliminando problemas de Contenido Mixto (Mixed Content) y CORS al operar bajo túneles ngrok o dominios externos.
- **Rediseño Visual del Portal**:
  - Armonización estética completa con la paleta de colores corporativa de IQISSMexico (fondo claro `bg-gray-50`, tarjetas blancas limpias y botones en azul institucional `bg-blue-600`).
  - Redacción empresarial profesional en toda la interfaz sin tecnicismos ni aclaraciones entre paréntesis.

### Eliminado

- Microservicio independiente y directorio `webhook/`.
- Dependencia redundante de `webhook/requirements.txt` en `requirements-dev.txt`.
- Variable de entorno `NEXT_PUBLIC_API_URL` por ser innecesaria tras la implementación de proxy rewrites.
- Envíos nativos de formularios HTML que provocaban recargas involuntarias de página en el login.

### Seguridad

- **Cifrado en Reposo**: Almacenamiento de tokens de acceso permanente de WhatsApp mediante cifrado simétrico AES-256-GCM.
- **Protección Anti-SSRF**: Bloqueo de peticiones dirigidas a direcciones IP privadas, de loopback (`localhost`, `127.0.0.1`, `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`, `169.254.0.0/16`) y validación obligatoria de protocolo HTTPS para las URLs de destino de los clientes.
- **Validación Criptográfica de Meta**: Verificación obligatoria de la cabecera `X-Hub-Signature-256` utilizando `META_APP_SECRET`.
- **Aislamiento de Credenciales**: `META_APP_SECRET` confinado de forma estricta al backend (`api/.env`), inaccesible para el navegador.

---

## [1.0.0] - 2026-08-30

### Añadido

- Arquitectura inicial de microservicios con orquestación mediante Docker Compose.
- Sitio web principal de IQISSMexico en Next.js.
- Microservicio de Chatbot con soporte de inteligencia artificial y embeddings vectoriales (pgvector).
- API Central en FastAPI conectada a PostgreSQL.

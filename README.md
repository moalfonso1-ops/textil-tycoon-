
# 🏭 Textil Tycoon

Juego idle/tycoon de fábricas textiles, desarrollado en HTML, CSS y JavaScript y preparado para Android mediante Capacitor.

## Características

- Seis fábricas textiles.
- Producción manual y automática.
- Contratación de jefes.
- Mejoras de marca y mercado.
- Tienda de gemas de prueba.
- Mejoras permanentes.
- Sistema de prestigio.
- Guardado automático local.
- Ganancias mientras no estás jugando.
- Maquetas industriales 2D animadas.
- Efectos de sonido con opción de silenciarlos.

## Estructura

```text
.
├── .github/
│   └── workflows/
│       └── apk.yml
├── capacitor.config.json
├── package.json
└── www/
    └── index.html
```

El archivo principal del juego es `www/index.html`.

## Crear APK desde GitHub

1. Abre el repositorio.
2. Entra en Actions.
3. Selecciona Construir APK.
4. Pulsa Run workflow.
5. Espera a que termine la compilación.
6. Abre la ejecución completada.
7. Descarga el artefacto textil-tycoon-apk.
8. Extrae el ZIP.
9. Instala app-debug.apk en tu Android.

También se inicia una compilación automáticamente al subir cambios a main.

## Compilar localmente

Requisitos: Node.js 20 o superior, Java JDK 21 y Android SDK.

```bash
npm install
npx cap add android
npx cap sync android
cd android
./gradlew assembleDebug
```

El APK se genera en:

```text
android/app/build/outputs/apk/debug/app-debug.apk
```

## Actualizar el juego

1. Edita www/index.html.
2. Guarda los cambios en main.
3. GitHub Actions iniciará la compilación.
4. Descarga el nuevo APK cuando finalice.

## Importante

Este proyecto genera un APK debug para pruebas.

La tienda de gemas es demostrativa. Todavía no hay compras reales de Google Play ni anuncios integrados.

Para monetizar el juego habrá que integrar facturación de Google Play y un SDK publicitario.

La música de fondo no está incluida en esta versión; los efectos de sonido son locales.

## Identificador Android

com.textiltycoon.game

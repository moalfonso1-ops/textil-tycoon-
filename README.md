🏭 Textil Tycoon

Juego de simulación empresarial tipo Tycoon, desarrollado en HTML, CSS y JavaScript, preparado para Android mediante Capacitor.

Construye tu propio imperio industrial textil, administra fábricas, contrata empleados, mejora tu marca y aumenta tus ingresos.

🎮 Características actuales

- 6 fábricas textiles diferentes.
- Producción manual y automática.
- Contratación de jefes para automatizar fábricas.
- Mejoras de velocidad de producción.
- Sistema de marca y mercado.
- Mejoras de ingresos permanentes.
- Sistema de gemas y prestigio.
- Ganancias automáticas mientras el jugador está desconectado.
- Guardado automático de partidas en el dispositivo.
- Maquetas industriales animadas.
- Interfaz adaptable a teléfonos móviles.
- Sistema de ajustes de sonido.
- Control independiente del volumen de efectos.
- Música ambiental de fondo en formato MP3.
- Control para activar y desactivar la música.
- Configuración de volumen de música.
- Preparado para futuras funciones de sincronización con Google y Firebase.

🎵 Música y sonido

La música ambiental del juego se encuentra en:

"www/textil_tycoon_ambient_loop.mp3"

El juego utiliza reproducción local mediante HTML Audio.

La música puede activarse, desactivarse y regularse desde el menú Ajustes.

Los efectos de sonido se generan localmente mediante Web Audio API.

📁 Estructura del proyecto

textil-tycoon/
│
├── .github/
│   └── workflows/
│       └── apk.yml
│
├── www/
│   ├── index.html
│   └── textil_tycoon_ambient_loop.mp3
│
├── capacitor.config.json
├── package.json
├── .gitignore
└── README.md

⚙️ Tecnologías

- HTML5
- CSS3
- JavaScript
- Canvas API
- Web Audio API
- LocalStorage
- Capacitor 7
- Android

📱 Aplicación Android

Identificador de aplicación:

"com.textiltycoon.game"

Nombre de aplicación:

"Textil Tycoon"

Directorio web:

"www"

🛠️ Generar APK desde GitHub

El proyecto dispone de un flujo de compilación automática mediante GitHub Actions.

Compilación automática

Al subir cambios a la rama "main", GitHub Actions inicia una nueva compilación.

Compilación manual

1. Entrar al repositorio.
2. Abrir la pestaña Actions.
3. Seleccionar Construir APK.
4. Pulsar Run workflow.
5. Esperar a que termine la compilación.
6. Abrir la ejecución completada.
7. Descargar el artefacto "textil-tycoon-apk".
8. Extraer el archivo ZIP.
9. Instalar "app-debug.apk" en Android.

💻 Compilación local

Requisitos:

- Node.js 20 o superior.
- Java JDK 21.
- Android SDK.

Comandos:

npm install
npx cap add android
npx cap sync android
cd android
./gradlew assembleDebug

Ubicación del APK:

android/app/build/outputs/apk/debug/app-debug.apk

☁️ Funciones futuras

Las siguientes funciones todavía requieren implementación:

- Inicio de sesión con Google.
- Integración con Firebase Authentication.
- Sincronización de partidas en la nube.
- Recuperación de partidas entre dispositivos.
- Compras integradas mediante Google Play.
- Sistema real de anuncios.
- Eliminación de anuncios mediante compras.

La tienda de gemas actual es demostrativa y no realiza transacciones reales.

🔄 Actualización del juego

Para actualizar el proyecto:

1. Editar "www/index.html" o los recursos correspondientes.
2. Mantener los archivos multimedia dentro de "www".
3. Guardar los cambios en la rama "main".
4. Esperar la compilación de GitHub Actions.
5. Descargar e instalar el nuevo APK.

📌 Estado del proyecto

Textil Tycoon se encuentra en desarrollo activo.

Esta versión incorpora música ambiental local, ajustes de audio, producción industrial, mejoras, prestigio y guardado automático.

---

Textil Tycoon
Construye tu imperio. Domina la industria textil. 🏭
# Genera las páginas de motarch-web con cabecera y pie comunes.
import sys, pathlib
OUT = pathlib.Path(sys.argv[1])
P = '<mark class="pendiente">{}</mark>'
RESP_NAME = 'Alejandro Abanses'
RESP_NIF = 'DNI 25210225V'
RESP_ADDR = 'Calle Campamento 13, 50191 Juslibol, Zaragoza'
MAIL = '<a href="mailto:soporte@motarch.es">soporte@motarch.es</a>'
UPDATED = '18 de diciembre de 2026'

NAV = [('index.html', '/', 'Inicio'), ('privacidad.html', '/privacidad', 'Privacidad'),
       ('condiciones.html', '/condiciones', 'Condiciones'), ('soporte.html', '/soporte', 'Soporte')]

def page(file, title, desc, body, home=False):
    main_cls = ' class="home"' if home else ''
    nav = ''.join(f'<a href="{href}"{" aria-current=\"page\"" if f == file else ""}>{label}</a>' for f, href, label in NAV)
    path = next(href for f, href, _ in NAV if f == file) if any(f == file for f, _, _ in NAV) else '/'
    html = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://motarch.es{path}">
<meta name="theme-color" content="#F2F1EE" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0E0E0F" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Motarch">
<meta property="og:locale" content="es_ES">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://motarch.es{path}">
<meta property="og:image" content="https://motarch.es/apple-touch-icon.png">
<link rel="icon" href="/logo.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/BarlowCondensed_700Bold.ttf" as="font" type="font/ttf" crossorigin>
<link rel="stylesheet" href="/style.css">
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<header>
<a class="brand" href="/" aria-label="Motarch, inicio"><img src="/logo.svg" alt="">Motarch</a>
<nav aria-label="Principal">{nav}</nav>
</header>
<main id="contenido"{main_cls}>
{body.strip()}
</main>
<footer>
<nav aria-label="Legal"><a href="/privacidad">Privacidad</a><a href="/condiciones">Condiciones</a><a href="/soporte">Soporte</a></nav>
<p>© 2026 Motarch · <a href="mailto:soporte@motarch.es">soporte@motarch.es</a></p>
</footer>
</body>
</html>
'''
    (OUT / file).write_text(html, encoding='utf-8')

# Cuentakilómetros de la portada: los mismos rodillos que en la app (src/components/Odometer.tsx).
KM = '018452'
REELS = ''.join(f'<span class="cell"><span class="reel" style="--d:{d}">0 1 2 3 4 5 6 7 8 9</span></span>' for d in KM)

FEATURES = [
    ('Todo el historial', 'Mantenimientos, averías, piezas, talleres y lo que costó cada cosa, moto a moto.'),
    ('Avisos antes de que toque', 'Aceite, cadena o correa, ITV y seguro: te avisa por kilómetros o por fecha.'),
    ('Kilómetros u horas', 'Las motos de campo cuentan horas de motor, y la app también.'),
    ('Los papeles, a mano', 'Facturas, fotos, ITV, seguro y otros vencimientos, junto a cada moto.'),
    ('Lo que te cuesta', 'El gasto por año y por categoría, y la comparativa entre tus motos.'),
    ('Si vendes la moto', 'Pasa el historial al comprador con un código. Con PRO, también en PDF.'),
]
FEATURE_HTML = ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in FEATURES)

page('index.html', 'Motarch: el cuaderno de mantenimiento de tu moto',
     'Lleva el mantenimiento, las averías, la ITV, el seguro y los gastos de tus motos en el móvil.', f'''
<section class="hero">
<div class="wrap">
<div class="copy">
<h1>El cuaderno de mantenimiento de tu moto</h1>
<p class="lead">Apunta cada revisión, avería y gasto. Motarch te avisa del aceite, la cadena, la ITV y el seguro antes de que toque.</p>
<p class="soon">Próximamente en App Store y Google Play</p>
</div>
<div class="dash" role="img" aria-label="Cuentakilómetros con 18.452 km y matrícula 1234 KLM, como en la app">
<div class="odo"><span class="cells">{REELS}</span><span class="unit">km</span></div>
<span class="plate"><span class="eu">E</span>1234 KLM</span>
</div>
</div>
</section>
<section class="features">
<div class="wrap">
<h2>Qué puedes hacer</h2>
<ul>{FEATURE_HTML}</ul>
<p class="contact">¿Dudas o sugerencias? Escríbenos a {MAIL}.</p>
</div>
</section>
''', home=True)

page('privacidad.html', 'Política de privacidad · Motarch', 'Cómo trata Motarch tus datos personales.', f'''
<h1>Política de privacidad</h1>
<p class="updated">Última actualización: {UPDATED}</p>

<h2>1. Quién es el responsable</h2>
<p>Responsable del tratamiento: {RESP_NAME}, {RESP_NIF}, {RESP_ADDR}.<br>
Contacto para cualquier cuestión de privacidad: {MAIL}.</p>

<h2>2. Qué datos tratamos</h2>
<p>Solo los que tú introduces en la app para llevar el historial de tus motos:</p>
<ul>
<li><strong>Datos de la cuenta:</strong> nombre, correo electrónico y contraseña (la contraseña se guarda cifrada; nadie puede leerla).</li>
<li><strong>Datos de tus motos:</strong> marca, modelo, año, matrícula, número de bastidor (VIN), kilómetros u horas, fechas de compra y matriculación.</li>
<li><strong>Historial:</strong> mantenimientos, averías, piezas, talleres, costes, ITV, seguros (aseguradora, número de póliza, teléfono de asistencia), vencimientos, tareas y notas.</li>
<li><strong>Archivos:</strong> fotos de tus motos y facturas o documentos que adjuntes.</li>
<li><strong>Preferencias:</strong> unidad de distancia, color de la app, idioma y ajustes de los avisos.</li>
</ul>
<p>No usamos herramientas de analítica, publicidad ni seguimiento, y no accedemos a tu ubicación, contactos ni micrófono. La cámara y la galería solo se usan cuando tú eliges hacer o adjuntar una foto.</p>
<p>Los avisos (ITV, seguro, mantenimientos, kilómetros) se programan en tu propio móvil; no se envían desde nuestros servidores.</p>

<h2>3. Para qué los usamos y con qué base legal</h2>
<ul>
<li><strong>Prestar el servicio</strong> (guardar y mostrar tu historial, sincronizarlo entre dispositivos, generar informes, estadísticas y avisos): ejecución del contrato que aceptas al crear la cuenta (art. 6.1.b RGPD).</li>
<li><strong>Enviarte correos necesarios</strong> (verificar tu correo, recuperar la contraseña): ejecución del contrato.</li>
<li><strong>Seguridad y prevención de abusos</strong> (por ejemplo, límites de intentos): interés legítimo (art. 6.1.f RGPD).</li>
</ul>
<p>No vendemos tus datos ni los usamos para publicidad.</p>

<h2>4. Con quién se comparten</h2>
<ul>
<li><strong>Supabase</strong> (base de datos, archivos y autenticación), como encargado del tratamiento. Los datos se alojan en la Unión Europea (Fráncfort, Alemania).</li>
<li><strong>Brevo</strong> (Francia), como encargado del tratamiento, para enviar los correos de verificación y recuperación de la contraseña. Solo recibe tu dirección de correo y el código que te enviamos.</li>
<li><strong>Transferencia de una moto:</strong> si tú decides transferir una moto a otra persona, esa persona recibe la moto con sus mantenimientos (incluidos los precios), averías, ITV, piezas y lecturas de kilómetros. No recibe tus fotos, facturas, seguros, vencimientos, tareas ni notas, ni ningún dato de tu cuenta.</li>
</ul>
<p>No hacemos transferencias internacionales de datos fuera del Espacio Económico Europeo.</p>

<h2>5. Cuánto tiempo los conservamos</h2>
<p>Mientras tengas la cuenta. Si borras un registro o un archivo, se elimina; los archivos sueltos se limpian cada noche. Si borras la cuenta, se eliminan tus datos y archivos de forma definitiva. Las copias de seguridad del proveedor se sobrescriben en un plazo máximo de 7 días.</p>

<h2>6. Tus derechos</h2>
<p>Puedes acceder a tus datos, rectificarlos, suprimirlos, oponerte o limitar su tratamiento y pedir su portabilidad:</p>
<ul>
<li><strong>Borrar la cuenta:</strong> desde la app, en Ajustes → Borrar cuenta. Si ya no tienes la app, escríbenos a {MAIL} desde el correo de tu cuenta.</li>
<li><strong>Copia de tus datos:</strong> escríbenos al correo de contacto y te la enviaremos en un formato reutilizable, sea cual sea tu plan. Con PRO también puedes exportar el historial en PDF o CSV desde la app.</li>
</ul>
<p>Si crees que no hemos atendido bien tu petición, puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es">www.aepd.es</a>).</p>

<h2>7. Menores</h2>
<p>Motarch no está dirigida a menores de 14 años. Si eres menor de 14, no crees una cuenta.</p>

<h2>8. Seguridad</h2>
<p>Las comunicaciones con nuestros servidores van cifradas (HTTPS). Cada usuario solo puede acceder a sus propios datos, y las reglas de acceso se comprueban en el servidor.</p>

<h2>9. Cambios</h2>
<p>Si cambiamos esta política, lo avisaremos en la app antes de que el cambio se aplique.</p>
''')

page('condiciones.html', 'Condiciones de uso · Motarch', 'Condiciones de uso de la app Motarch.', f'''
<h1>Condiciones de uso</h1>
<p class="updated">Última actualización: {UPDATED}</p>

<h2>1. Qué es Motarch</h2>
<p>Motarch es un cuaderno digital para llevar el mantenimiento, las averías, la ITV, el seguro y los gastos de tus motos. La presta {RESP_NAME}, {RESP_NIF}.</p>

<h2>2. Tu cuenta</h2>
<p>Para usar Motarch necesitas una cuenta con un correo que puedas verificar. Eres responsable de guardar tu contraseña y de que los datos que introduces sean tuyos o tengas derecho a usarlos. Puedes borrar la cuenta cuando quieras desde Ajustes.</p>

<h2>3. Planes</h2>
<ul>
<li><strong>FREE:</strong> gratis, con los límites indicados en la app (pantalla «Tu plan»).</li>
<li><strong>PRO:</strong> amplía esos límites y añade funciones como las estadísticas de gasto y la exportación del historial.</li>
</ul>
<p>PRO es una suscripción mensual que se contrata y se paga a través de App Store o Google Play. El precio se muestra en la app y en la tienda antes de contratarla. Se renueva automáticamente cada mes salvo que la canceles desde los ajustes de suscripciones de tu cuenta de Apple o Google al menos 24 horas antes de la renovación. Los reembolsos se rigen por las condiciones de la tienda en la que contrataste.</p>
<p>Si dejas de tener PRO, conservas todos tus datos, pero no podrás añadir más de lo que permite el plan FREE.</p>

<h2>4. Transferir una moto</h2>
<p>Al transferir una moto, su historial (mantenimientos con precios, averías, ITV, piezas y lecturas) pasa a la cuenta de quien acepta el código y deja de estar en la tuya. Es una acción que no se puede deshacer. Comparte el código solo con la persona que compra la moto.</p>

<h2>5. Avisos e información orientativa</h2>
<p>Los plazos de ITV, los intervalos de mantenimiento, la transmisión propuesta para cada modelo y los avisos son orientativos. Comprueba siempre la normativa vigente, las indicaciones del fabricante y la documentación oficial de tu moto. Motarch no sustituye la revisión de un profesional y no responde de las consecuencias de un aviso que no llegue o llegue tarde (por ejemplo, si desactivas los avisos en el móvil).</p>

<h2>6. Uso correcto</h2>
<p>No uses Motarch para fines ilegales, para intentar acceder a datos de otros usuarios ni para sobrecargar el servicio. Podemos suspender cuentas que incumplan estas condiciones.</p>

<h2>7. Disponibilidad</h2>
<p>Intentamos que Motarch funcione siempre, pero puede haber interrupciones por mantenimiento o causas ajenas. Te recomendamos exportar el historial de vez en cuando.</p>

<h2>8. Ley aplicable</h2>
<p>Estas condiciones se rigen por la ley española. Si eres consumidor, puedes acudir a los tribunales de tu domicilio.</p>

<h2>9. Contacto</h2>
<p>{MAIL}</p>
''')

page('soporte.html', 'Soporte · Motarch', 'Ayuda y contacto de Motarch.', f'''
<h1>Soporte</h1>
<p class="lead">¿Tienes un problema, una duda o una idea? Escríbenos a {MAIL} y te contestaremos lo antes posible.</p>
<p>Si es un problema con la app, dinos el modelo de tu móvil y qué estabas haciendo cuando pasó. Escríbenos desde el correo de tu cuenta si tiene que ver con tus datos.</p>

<h2>Preguntas frecuentes</h2>
<div class="card">
<h3>No me llega el código por correo</h3>
<p>Mira en la carpeta de spam o de promociones. El correo llega desde <strong>no-reply@motarch.es</strong>. Si pasados unos minutos no aparece, pide otro código desde la app.</p>
</div>
<div class="card">
<h3>He olvidado mi contraseña</h3>
<p>En la pantalla de inicio de sesión, pulsa «He olvidado mi contraseña». Te enviaremos un código para crear una nueva.</p>
</div>
<div class="card">
<h3>Cómo borro mi cuenta</h3>
<p>En la app, ve a Ajustes → Borrar cuenta. Se eliminan tus datos y archivos de forma definitiva. Si ya no tienes la app, escríbenos a {MAIL} desde el correo de tu cuenta.</p>
</div>
<div class="card">
<h3>He vendido la moto</h3>
<p>Desde la ficha de la moto puedes transferirla al comprador con su historial. Con PRO también puedes exportar el historial en PDF para entregarlo con la moto.</p>
</div>
<div class="card">
<h3>No me llegan los avisos</h3>
<p>Comprueba que las notificaciones de Motarch están permitidas en los ajustes del móvil y activadas en Ajustes → Notificaciones dentro de la app.</p>
</div>
''')
page('404.html', 'Página no encontrada · Motarch', 'Esta página no existe.', '''
<h1>Página no encontrada</h1>
<p class="lead">La dirección no existe o ha cambiado.</p>
<p><a href="/">Volver al inicio</a> · <a href="/soporte">Soporte</a></p>
''')
print('ok')

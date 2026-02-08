## ¿Qué has aprendido en esta práctica?

En esta práctica he aprendido a estructurar una aplicación Flask de forma modular utilizando Blueprints, separando claramente las rutas web y la API REST.  
También he comprendido cómo se despliega una aplicación en un entorno más cercano a producción usando Gunicorn y NGINX, en lugar del servidor de desarrollo de Flask.

Además, he aprendido a trabajar con Docker Compose para coordinar varios servicios y a ejecutar tests automáticos dentro del propio entorno Docker.

---

## ¿Qué problemas encontraste?

El principal problema fue al ejecutar los tests con pytest, ya que inicialmente intentaba acceder a la aplicación usando `localhost` desde dentro del contenedor, lo que provocaba errores de conexión.

También tuve dificultades al ejecutar scripts Bash en Windows debido a que algunos comandos como `chmod` no están disponibles.

---

## ¿Cómo los resolviste?

El problema de los tests se resolvió entendiendo el funcionamiento de la red de Docker y utilizando el nombre del servicio (`nginx`) como hostname en lugar de `localhost`.

En el caso del script Bash, se solucionó ejecutándolo directamente dentro del contenedor Docker, que sí dispone de un entorno Linux compatible.
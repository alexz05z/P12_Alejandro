## ¿Qué puerto usa Gunicorn?

Gunicorn ejecuta la aplicación Flask en el puerto **8000** dentro del contenedor `web`.

---

## ¿Qué hace el archivo nginx_app.conf?

El archivo `nginx_app.conf` configura NGINX como proxy inverso.  
Escucha en el puerto 80 y redirige todas las peticiones al servicio `web` en el puerto 8000, añadiendo además la cabecera `X-Proxied-By`.

---

## ¿Dónde se escriben los logs?

Los logs de la aplicación se escriben en el archivo:

logs/app.log


Este archivo se genera automáticamente mediante el sistema de logging configurado en Flask.

---

## ¿Para qué sirve wsgi.py?

El archivo `wsgi.py` actúa como punto de entrada para Gunicorn.  
Define la aplicación Flask que debe cargarse en producción y permite que Gunicorn la ejecute correctamente como servidor WSGI.
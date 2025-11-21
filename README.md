# Proyecto Control de Usuarios

Su objetivo será completar la aplicación web de login de usuarios para que esta misma sea probada con herramientas de seguridad y asi probar sus vulnerabilidades

Acciones por hacer:

- Completar el Login de usuarios creando usuarios de prueba 
- Usuarios de prueba en la base de datos para que estos sean validados en la aplicación y las futuras pruebas que se le realizaran a la misma

## Base de datos
Ya no es necesario crear la Base de Datos ya viene cargada dentro del proyecto y se llama ** usuarios_django.sql**

## Instalación
Para la instalación debemos tener los siguientes paquetes ya instalados y seguir estos requerimientos:

- Descargar este repositorio a su equipo en forma local
- Python en la version 3.13 ya instalada en sus equipos
- PIP que de cajon ya viene instalado con el núcleo de Python

- Crear un etorno virtual para instalación de los paquetes necesarios
- Instalar Django en la version **4.2.7**
- Instalar paquete de **PyMySQL** y **mysqlclient**

```
pip install django=="4.2.7"
pip install pymysql
pip install mysqlclient
```

- Cargar la Base de Datos **usuarios_django.sql** en el manejador de MySQL de xampp
- Al final ubicarnos en la carpeta principal
- Activar el entorno virtual y ejecutar la aplicación

```
python manage.py runserver
```

### Listo aplicación corriendo, éxito



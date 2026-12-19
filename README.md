# Catálogo de Manga y Figuras

Aplicación web desarrollada en **Python y Django** para administrar una colección personal de mangas y figuras, llevando el control de piezas adquiridas, lista de deseos (*wishlist*) e inversión total.

## Capturas

### Vista principal (resumen, filtros y tarjetas)
![Vista principal del catálogo](screenshots/catalogo-lista.png)

### Detalle de pieza
![Vista de detalle](screenshots/catalogo-detalle.png)

## Funcionalidades
- **CRUD completo:** alta, consulta, edición y eliminación de piezas con formularios de Django (`ModelForm`).
- **Gestión de imágenes:** subida y visualización de fotos locales con `Pillow`.
- **Buscador y filtros:** búsqueda por nombre o serie (`Q objects`) y filtros por tipo (*Manga / Figura*) y estado (*En colección / Wishlist / Vendido*).
- **Resumen automático:** cálculo en base de datos (`Sum` y `count`) del total de piezas, valor invertido y artículos en *wishlist*.
- **Interfaz en tema oscuro:** diseño responsivo con CSS Grid sin frameworks externos.

## Tecnologías utilizadas
- Python 3
- Django
- SQLite
- Pillow
- HTML5 / CSS3

## Cómo ejecutarlo localmente

```bash
# 1. Clonar el repositorio
git clone [https://github.com/Montero0980/catalogo-coleccion.git](https://github.com/Montero0980/catalogo-coleccion.git)
cd catalogo-coleccion

# 2. Crear y activar entorno virtual (Windows)
python -m venv venv
.\venv\Scripts\Activate.ps1

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Aplicar migraciones y ejecutar el servidor
python manage.py migrate
python manage.py runserver

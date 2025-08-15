# README.md

## 🚀 FastAPI TDD Template

Este proyecto está estructurado para comenzar con FastAPI usando TDD desde el inicio. Incluye:

- FastAPI + SQLModel
- Testing con Pytest
- Soporte para HTML templates (Jinja2)
- Separación de CSS (input/output)
- Configuración de entorno vía `.env`

## Contenido archivo `.env`

```
## Para desarrollo utilizar sqlite
# DATABASE_URL=sqlite:///./database.db

## Para producción usar PostgreSQL
DATABASE_URL=postgresql+psycopg://usuario:contraseña@localhost:5432/nombre_db
```

## 📦 Instalación

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

# Instalación de Tailwind CLI (Recomendado)

1. Ubicarse en raíz del proyecto

2. Ejecutar el comando:
```bash
npm install tailwindcss @tailwindcss/cli
```

3. Agregar link para cargar output.css ya sea en base.html o base.html (si no lo ha hecho ya)
```bash
<link href="{{ url_for('static', path='output.css') }}" rel="stylesheet">
```

4. Montar los static en main.py (si no lo ha hecho ya)
```bash
app.mount("/app/static", StaticFiles(directory="app/static"), name="static")
app.mount("/app/assets", StaticFiles(directory="app/assets"), name="assets")
```

5. Ejecutar el siguiente comando en una terminal aparte para el desarrollo:
```bash
npx tailwindcss -i ./app/assets/input.css -o ./app/static/output.css --watch
```

6. Ejecutar el siguiente comando para crear crear el CSS utilizado de Tailwind
```bash
npx tailwindcss -i ./app/assets/input.css -o ./app/static/output.css --minify
```

## Instalación de PostgreSQL

1. Ejecutar comando
```bash
sudo apt install postgresql
```

2. Iniciar automaticamente al iniciar el sistema
```bash
sudo systemctl enable postgresql
```

3. Entrar al shell de postgresql como usuario root `postgres`
```bash
sudo -i -u postgres
psql
```

4. Crear un usuario para el proyecto
```bash
CREATE USER nombre_usuario WITH PASSWORD 'tu_contraseña';
```

5. Crear una base de datos para el proyecto
```bash
CREATE DATABASE nombre_basedatos OWNER nombre_usuario;
```

6. Probar acceso con nuevo usuario
```bash
psql -U nombre_usuario -d nombre_basedatos -h localhost
```

## Ejecución

```bash
uvicorn app.main:app --reload --port 8000
```

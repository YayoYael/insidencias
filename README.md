```markdown
# Mini‑App: Registro de Incidencias (Flask)

Pequeña aplicación en Flask para crear, listar, ver, editar y eliminar incidencias usando SQLite.

Requisitos:
- Python 3.8+
- Visual Studio Code (recomendado) o Visual Studio
- virtualenv (recomendado)

Pasos rápidos:

1. Abre la carpeta del proyecto en Visual Studio Code.
2. Crea y activa un entorno virtual:
   - Windows (PowerShell):
     python -m venv venv
     .\venv\Scripts\Activate.ps1
   - Windows (cmd):
     python -m venv venv
     venv\Scripts\activate
   - macOS/Linux:
     python3 -m venv venv
     source venv/bin/activate
3. Instala dependencias:
   pip install -r requirements.txt
4. Ejecuta la app:
   python app.py
   Abre en el navegador: http://127.0.0.1:5000

Nota: La base de datos SQLite (incidencias.db) se crea automáticamente la primera vez que visitas la aplicación. Cambia SECRET_KEY antes de usar en producción.
```
# Instrucciones para Configurar PostgreSQL

## 📋 Paso 1: Instalar PostgreSQL

### Windows
1. Descarga PostgreSQL desde: https://www.postgresql.org/download/windows/
2. Ejecuta el instalador
3. Durante la instalación:
   - Deja el puerto por defecto: `5432`
   - Configura una contraseña para el usuario `postgres` (guárdala, la necesitarás)
   - Deja los demás valores por defecto

### Verificar Instalación
Abre una terminal y ejecuta:
```bash
psql --version
```

## 📋 Paso 2: Crear la Base de Datos

1. Abre **pgAdmin** (viene con PostgreSQL) o usa la terminal

2. **Opción A: Usando pgAdmin**
   - Abre pgAdmin
   - Conéctate al servidor (usuario: postgres, contraseña: la que configuraste)
   - Click derecho en "Databases" → "Create" → "Database"
   - Nombre: `helpdeskpro`
   - Click "Save"

3. **Opción B: Usando Terminal (psql)**
   ```bash
   # Conectarse a PostgreSQL
   psql -U postgres
   
   # Ingresar tu contraseña cuando te la pida
   
   # Crear la base de datos
   CREATE DATABASE helpdeskpro;
   
   # Salir
   \q
   ```

## 📋 Paso 3: Crear las Tablas

Ejecuta el script SQL que creé:

**Opción A: Desde pgAdmin**
1. Click derecho en la base de datos `helpdeskpro`
2. Selecciona "Query Tool"
3. Abre el archivo `database/schema.sql`
4. Copia todo el contenido y pégalo en el Query Tool
5. Click en "Execute" (▶️)

**Opción B: Desde Terminal**
```bash
psql -U postgres -d helpdeskpro -f database/schema.sql
```

Ingresa tu contraseña cuando te la pida.

## 📋 Paso 4: Configurar la Aplicación

1. **Crea el archivo `.env`** en la raíz del proyecto:
   ```bash
   # Copia el ejemplo
   copy .env.example .env
   ```

2. **Edita el archivo `.env`** con tus datos:
   ```env
   USE_POSTGRESQL=true
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=helpdeskpro
   DB_USER=postgres
   DB_PASSWORD=tu_contraseña_aqui
   ```

3. **Instala las dependencias**:
   ```bash
   pip install psycopg2-binary python-dotenv
   ```

   O instala todo:
   ```bash
   pip install -r requirements.txt
   ```

## 📋 Paso 5: Probar la Conexión

Ejecuta la aplicación:
```bash
python main.py
```

Deberías ver:
```
✅ Pool de conexiones a PostgreSQL creado exitosamente
INFO:     Started server process
INFO:     Uvicorn running on http://0.0.0.0:8000
```

## ✅ Verificar que Funciona

1. Abre http://localhost:8000/docs
2. Crea un ticket usando la API
3. Verifica en PostgreSQL que se guardó:
   ```sql
   -- En pgAdmin o psql
   SELECT * FROM tickets;
   ```

## 🔧 Solución de Problemas

### Error: "could not connect to server"
- Verifica que PostgreSQL esté corriendo
- En Windows: Servicios → busca "postgresql" → debe estar "En ejecución"
- En Linux: `sudo systemctl status postgresql`
- En macOS: `brew services list`

### Error: "authentication failed"
- Verifica usuario y contraseña en `.env`
- La contraseña es la que configuraste durante la instalación

### Error: "database does not exist"
- Asegúrate de crear la base de datos `helpdeskpro`
- Verifica el nombre en `.env` (DB_NAME)

### Error: "relation tickets does not exist"
- Ejecuta el script `database/schema.sql` para crear la tabla

## 🔄 Cambiar entre Memoria y PostgreSQL

En el archivo `.env`:
- `USE_POSTGRESQL=true` → Usa PostgreSQL (persistente)
- `USE_POSTGRESQL=false` → Usa memoria (se pierde al reiniciar)

## 📊 Comandos SQL Útiles

```sql
-- Ver todos los tickets
SELECT * FROM tickets;

-- Contar tickets por estado
SELECT estado, COUNT(*) FROM tickets GROUP BY estado;

-- Ver tickets de alta prioridad
SELECT * FROM tickets WHERE prioridad = 'alta';

-- Ver tickets asignados a un técnico
SELECT * FROM tickets WHERE tecnico_asignado = 'María González';

-- Eliminar todos los tickets (cuidado!)
-- TRUNCATE TABLE tickets;
```


# Configuración de Base de Datos PostgreSQL

## Instalación de PostgreSQL

### Windows
1. Descarga PostgreSQL desde: https://www.postgresql.org/download/windows/
2. Instala PostgreSQL con el instalador
3. Durante la instalación, configura una contraseña para el usuario `postgres`

### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
```

### macOS
```bash
brew install postgresql
brew services start postgresql
```

## Crear la Base de Datos

1. Abre una terminal/consola de PostgreSQL (psql) o pgAdmin

2. Conéctate como superusuario:
```bash
psql -U postgres
```

3. Crea la base de datos:
```sql
CREATE DATABASE helpdeskpro;
```

4. Conéctate a la base de datos:
```sql
\c helpdeskpro
```

5. Ejecuta el script de creación de tablas:
```bash
psql -U postgres -d helpdeskpro -f database/schema.sql
```

O copia y pega el contenido de `database/schema.sql` en psql.

## Configuración de la Aplicación

1. Copia el archivo `.env.example` a `.env`:
```bash
copy .env.example .env
```

2. Edita el archivo `.env` con tus credenciales de PostgreSQL:
```env
USE_POSTGRESQL=true
DB_HOST=localhost
DB_PORT=5432
DB_NAME=helpdeskpro
DB_USER=postgres
DB_PASSWORD=tu_contraseña_aqui
```

3. Instala las dependencias:
```bash
pip install -r requirements.txt
```

4. Ejecuta la aplicación:
```bash
python main.py
```

## Verificar la Conexión

Una vez iniciada la aplicación, deberías ver:
```
✅ Pool de conexiones a PostgreSQL creado exitosamente
```

Si ves un error, verifica:
- PostgreSQL está corriendo
- Las credenciales en `.env` son correctas
- La base de datos `helpdeskpro` existe
- La tabla `tickets` fue creada correctamente

## Cambiar entre Memoria y PostgreSQL

En el archivo `.env`:
- `USE_POSTGRESQL=true` → Usa PostgreSQL
- `USE_POSTGRESQL=false` → Usa memoria (sin persistencia)

## Comandos Útiles de PostgreSQL

```sql
-- Ver todas las tablas
\dt

-- Ver estructura de la tabla tickets
\d tickets

-- Ver todos los tickets
SELECT * FROM tickets;

-- Contar tickets
SELECT COUNT(*) FROM tickets;

-- Ver tickets por estado
SELECT estado, COUNT(*) FROM tickets GROUP BY estado;
```


# Instalación de Node.js para el Frontend

## 📋 Instalación de Node.js

### Opción 1: Descargar desde el sitio oficial (Recomendado)

1. **Ve a**: https://nodejs.org/
2. **Descarga la versión LTS** (Long Term Support) - Recomendada para la mayoría de usuarios
3. **Ejecuta el instalador** y sigue las instrucciones:
   - Acepta los términos
   - Deja las opciones por defecto (incluye npm)
   - Instala todas las herramientas necesarias
4. **Reinicia tu terminal** después de la instalación

### Opción 2: Usando Chocolatey (si lo tienes instalado)

```powershell
choco install nodejs-lts
```

### Verificar Instalación

Después de instalar, reinicia tu terminal y verifica:

```bash
node --version
npm --version
```

Deberías ver algo como:
```
v20.x.x
10.x.x
```

## 🚀 Después de Instalar Node.js

1. **Navega al directorio frontend**:
```bash
cd frontend
```

2. **Instala las dependencias**:
```bash
npm install
```

3. **Inicia el servidor de desarrollo**:
```bash
npm run dev
```

El frontend estará disponible en: `http://localhost:3000`

## 📝 Notas

- **Node.js** incluye **npm** automáticamente
- La versión LTS es la más estable y recomendada
- Si tienes problemas, asegúrate de reiniciar tu terminal después de instalar

## 🆘 Alternativa: Frontend Simple (HTML/CSS/JS)

Si prefieres no instalar Node.js, puedo crear una versión simple del frontend usando solo HTML, CSS y JavaScript vanilla que no requiere instalación.

¿Quieres que te ayude con eso?



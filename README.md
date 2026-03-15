# SmartBudget PWA 📱

App de finanzas personales instalable en Android (y cualquier dispositivo).

## Archivos incluidos

```
smartbudget-pwa/
├── index.html      ← App completa
├── manifest.json   ← Configuración PWA
├── sw.js           ← Service Worker (offline + caché)
├── icons/
│   ├── icon-192.png
│   └── icon-512.png
└── README.md
```

## Cómo publicarla GRATIS en GitHub Pages (5 minutos)

### Paso 1 — Crea una cuenta en GitHub
Ve a https://github.com y regístrate (gratis).

### Paso 2 — Crea un repositorio nuevo
1. Clic en "New repository"
2. Nombre: `smartbudget` (o el que quieras)
3. Marca "Public"
4. Clic en "Create repository"

### Paso 3 — Sube los archivos
1. En la página del repositorio, clic en "uploading an existing file"
2. Arrastra TODOS los archivos de esta carpeta:
   - index.html
   - manifest.json
   - sw.js
   - La carpeta icons/ (con los dos PNG)
3. Clic en "Commit changes"

### Paso 4 — Activa GitHub Pages
1. Ve a Settings → Pages
2. En "Source" selecciona: Branch: main / Folder: / (root)
3. Clic en "Save"
4. Espera 1-2 minutos

### Paso 5 — Tu URL estará lista
Tu app estará en:
`https://TU-USUARIO.github.io/smartbudget/`

---

## Cómo instalar en Android

1. Abre Chrome en tu Android
2. Entra a tu URL de GitHub Pages
3. Chrome mostrará automáticamente un banner "Agregar a pantalla de inicio"
4. O ve a Menú (⋮) → "Agregar a pantalla de inicio"
5. ¡Listo! SmartBudget aparece como app en tu celular

## ¿Por qué los datos son seguros?

Esta versión usa **IndexedDB** — una base de datos real del navegador:
- No se borra con la caché (a diferencia de localStorage)
- Persiste aunque cierres Chrome
- Solo se borra si limpias manualmente los datos del sitio
- Funciona 100% offline una vez instalada

## Extras opcionales

- **Backup manual**: usa el botón "Exportar a CSV" en Perfil → guarda el archivo en Google Drive
- **Sincronización futura**: se puede agregar Firebase (gratis hasta cierto uso) para sync entre dispositivos

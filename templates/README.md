# Cercalia pdoc Custom Templates

Este directorio contiene los templates personalizados para la generación de documentación HTML del SDK de Cercalia usando **pdoc**.

## 📁 Estructura

```
templates/
├── logo.svg        # Logo de Cercalia (180×60px max)
├── theme.css       # Paleta de colores de la marca Cercalia
├── custom.css      # Estilos adicionales y refinamientos
└── README.md       # Este archivo
```

## 🎨 Paleta de Colores Cercalia

Los templates utilizan la paleta oficial de colores de Cercalia:

### Colores Primarios
- **Primary Main**: `#2E7D32` (Green 800) - Links, elementos activos
- **Primary Light**: `#4CAF50` (Green 500) - Estados hover
- **Primary Dark**: `#1B5E20` (Green 900) - Encabezados principales

### Colores Secundarios
- **Secondary Main**: `#1976D2` (Blue 700) - Nombres de clases/funciones
- **Secondary Light**: `#42A5F5` (Blue 400) - Alertas info
- **Secondary Dark**: `#0D47A1` (Blue 900) - Texto de alertas

### Colores de Estado
- **Success**: `#2E7D32` / `#81C784` (Green)
- **Warning**: `#ED6C02` / `#FFB74D` (Orange)
- **Error**: `#D32F2F` / `#EF5350` (Red)

### Escala de Grises
- **Grey 50-900**: De `#FAFAFA` a `#212121`
- Usados para backgrounds, bordes y texto secundario

## 🖼️ Logo

- **Archivo**: `logo.svg` (11KB)
- **Fuente**: `https://clients.dev.cercalia.com/img/logo_cercalia_01.svg`
- **Dimensiones máximas**: 180px × 60px (desktop), 140px × 48px (mobile)
- **Link**: Apunta a `https://www.cercalia.com/`

## 🛠️ Uso

Para regenerar la documentación con el template personalizado:

```bash
make docs
```

O manualmente:

```bash
pdoc -o docs/ \
  --template-directory templates/ \
  --logo templates/logo.svg \
  --logo-link https://www.cercalia.com/ \
  cercalia
```

## ✨ Características del Template

### theme.css
- Define las variables CSS de color para pdoc
- Paleta completa de colores Cercalia
- Colores semánticos para código (syntax highlighting)

### custom.css
- **Logo**: Restricciones de dimensiones y hover effects
- **Alertas**: Colores personalizados (success, warning, error, info)
- **Navegación**: Estilos mejorados para sidebar y links
- **Tipografía**: Encabezados con colores de marca
- **Código**: Bloques con borde verde y fondo gris claro
- **Interactividad**: Botones, focus states y transiciones
- **Responsive**: Adaptaciones para mobile y print

## 📝 Modificación

Para personalizar aún más los templates:

1. **Colores**: Editar `theme.css` (variables CSS)
2. **Estilos**: Editar `custom.css` (reglas específicas)
3. **Logo**: Reemplazar `logo.svg` con otro archivo

Después de cualquier cambio, ejecutar:

```bash
make docs
```

## 🔗 Referencias

- [pdoc Documentation](https://pdoc.dev/)
- [pdoc Template Customization](https://pdoc.dev/docs/pdoc.html#edit-pdocs-html-template)
- [Cercalia Website](https://www.cercalia.com/)
- [Cercalia API Docs](https://docs.cercalia.com/docs/)

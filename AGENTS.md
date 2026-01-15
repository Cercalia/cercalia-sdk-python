# AGENTS.md - Cercalia SDK Python

Guía completa para agentes de IA que trabajen en este proyecto.

---

## 📋 Índice

1. [Descripción del Proyecto](#descripción-del-proyecto)
2. [Tecnologías](#tecnologías)
3. [Estructura del Proyecto](#estructura-del-proyecto)
4. [Reglas de Oro](#reglas-de-oro)
5. [Arquitectura y Patrones](#arquitectura-y-patrones)
6. [Validación Obligatoria](#validación-obligatoria)
7. [Buenas Prácticas](#buenas-prácticas)
8. [Comandos Útiles](#comandos-útiles)

---

## Descripción del Proyecto

SDK Python moderno y type-safe para **Cercalia Web Services API v2** - plataforma de servicios geoespaciales (geocodificación, routing, POIs, isócronas, mapas estáticos, etc.).

**API Base:** `https://lb.cercalia.com/services/v2/json`  
**Cobertura:** Mundo
**Autenticación:** API key

### Servicios Implementados (11)

| Servicio | Módulo | Propósito |
|----------|--------|-----------|
| Geocoding | `geocoding_service.py` | Direcciones → Coordenadas |
| Reverse Geocoding | `reversegeocoding_service.py` | Coordenadas → Direcciones |
| Routing | `routing_service.py` | Cálculo de rutas (coche/camión/peatón) |
| Suggest | `suggest_service.py` | Autocompletado de direcciones/POIs |
| POI | `poi_service.py` | Búsqueda de Puntos de Interés |
| Isochrone | `isochrone_service.py` | Áreas de alcanzabilidad |
| Proximity | `proximity_service.py` | Cálculos de distancia/vecinos |
| Geofencing | `geofencing_service.py` | Operaciones espaciales (punto en polígono) |
| Geoment | `geoment_service.py` | Geometrías administrativas (GeoJSON/WKT) |
| Snap to Road | `snaptoroad_service.py` | Ajuste de trazas GPS a vías |
| Static Maps | `staticmaps_service.py` | Generación de imágenes de mapas |

---

## Tecnologías

### Core Stack

```toml
Python: >=3.12 (desarrollo en 3.13.7)
Dependencies:
  - requests>=2.31.0    # Cliente HTTP
  - pydantic>=2.5.0     # Validación y serialización

Dev Dependencies:
  - pytest>=7.4.0       # Testing
  - pytest-cov>=4.1.0   # Cobertura
  - mypy>=1.7.0         # Type checker
  - ruff>=0.1.0         # Linter + Formatter
  - types-requests      # Type stubs
```

### Build System

- **Build:** `setuptools>=68.0` + `wheel`
- **Config:** `pyproject.toml` (PEP 518/621)
- **Distribution:** Source dist + wheel

### Features de Python Moderno

- Type unions: `str | None` (no `Optional[str]`)
- Generics nativos: `list[Model]` (no `List[Model]`)
- Pydantic v2 con Field validators
- Google-style docstrings
- 100% type coverage (strict mypy)

---

## Estructura del Proyecto

```
cercalia-sdk-python/
├── cercalia/
│   ├── __init__.py                # Exports públicos
│   ├── config.py                  # Configuración SDK
│   ├── services/                  # servicios
│   │   ├── cercalia_client.py     # Base abstracta para todos los servicios
│   │   ├── geocoding_service.py
│   │   ├── reversegeocoding_service.py
│   │   ├── routing_service.py
│   │   ├── suggest_service.py
│   │   ├── poi_service.py
│   │   ├── isochrone_service.py
│   │   ├── proximity_service.py
│   │   ├── geofencing_service.py
│   │   ├── geoment_service.py
│   │   ├── snaptoroad_service.py
│   │   └── staticmaps_service.py
│   ├── types/                     # modelos Pydantic
│   │   ├── api_response.py        # Helpers de parsing
│   │   ├── common.py              # Tipos base (Coordinate, BoundingBox)
│   │   ├── geocoding.py
│   │   ├── reversegeocoding.py
│   │   ├── routing.py
│   │   ├── suggest.py
│   │   ├── poi.py
│   │   ├── isochrone.py
│   │   ├── proximity.py
│   │   ├── geofencing.py
│   │   ├── geoment.py
│   │   ├── snaptoroad.py
│   │   └── staticmaps.py
│   └── utils/
│       ├── logger.py              # Logging service
│       └── retry.py               # Retry logic con backoff exponencial
├── tests/                         # tests de integración
│   ├── test_geocoding_service.py
│   ├── test_reversegeocoding_service.py
│   └── ... (12 archivos test_*.py)
├── examples/                      # ejemplos completos
│   ├── main.py                    # Workflow completo
│   ├── geocoding.py
│   ├── reversegeocoding.py
│   └── ... (12 archivos .py)
├── pyproject.toml                 # Configuración única (build, deps, tools)
├── Makefile                       # Comandos de desarrollo
├── README.md                      # Documentación usuario
└── AGENTS.md                      # Este archivo
```

---

## Reglas de Oro

### 🚨 CRÍTICO - Integridad de Datos

Estas reglas son **OBLIGATORIAS** y están referenciadas en múltiples archivos del código:

#### 1. **NO valores fallback**
```python
# ✅ CORRECTO
locality: str | None  # Puede ser None si API no lo provee

# ❌ INCORRECTO
locality: str = "Unknown"  # ¡NO fallbacks!
```

#### 2. **Sin coordenadas por defecto**
```python
# ✅ CORRECTO
coord: Coordinate  # Requerido, no None

# ❌ INCORRECTO
coord: Coordinate = Coordinate(lat=0, lng=0)  # ¡NO (0,0) por defecto!
```

#### 3. **Usar 'locality' NO 'city'**
```python
# ✅ CORRECTO
locality: str | None
locality_code: str | None

# ❌ INCORRECTO
city: str | None  # Inconsistente con nomenclatura
```

#### 4. **Mapeo 1:1 con API**
Preservar exactamente la estructura que devuelve la API Cercalia sin transformaciones.

#### 5. **Transparencia en geometrías**
Siempre preservar metadatos del tipo de geometría (Point, LineString, Polygon, etc.).

#### 6. **Excluir campos null de respuesta**
```python
# Usar exclude_none en Pydantic
model.model_dump(exclude_none=True)
```

---

## Arquitectura y Patrones

### 1. Service Layer Pattern

**Base abstracta:**
```python
class CercaliaClient(ABC):
    """Base para todos los servicios"""
    def __init__(self, config: CercaliaConfig) -> None:
        self.config = config
    
    def _request(self, params: dict[str, str], operation: str) -> dict[str, Any]:
        """HTTP request común con retry + error handling"""
```

**Implementaciones:**
```python
class GeocodingService(CercaliaClient):
    def geocode(self, options: GeocodingOptions) -> list[GeocodingCandidate]:
        """Geocodificar dirección"""
```

### 2. Options Pattern (DTOs con Pydantic)

```python
class GeocodingOptions(BaseModel):
    """Parámetros de búsqueda tipados"""
    street: str | None = None
    locality: str | None = None
    country_code: str | None = None
    limit: int | None = None
    
    model_config = ConfigDict(
        populate_by_name=True,
        use_enum_values=True,
        exclude_none=True  # ¡No devolver nulls!
    )

# Uso
results = service.geocode(GeocodingOptions(
    street="Gran Vía",
    locality="Madrid"
))
```

### 3. API Response Helpers

Funciones para manejar el formato único de Cercalia:

```python
def get_cercalia_attr(obj: dict, key: str) -> str | None:
    """Extraer atributos con @ prefix"""

def get_cercalia_value(obj: dict | str) -> str | None:
    """Manejar formatos: value, $valor, @value"""

def ensure_cercalia_array(item: Any | list) -> list:
    """Normalizar items únicos o arrays"""
```

### 4. Jerarquía de Clases

```
ABC
 └── CercaliaClient
      ├── GeocodingService
      ├── ReverseGeocodingService
      ├── RoutingService
      └── ... (11 servicios)

BaseModel (Pydantic)
 ├── Config Models (CercaliaConfig, SDKConfig, *Options)
 ├── Result Models (GeocodingCandidate, RouteResult, ...)
 └── Component Models (Coordinate, BoundingBox, ...)
```

---

## Validación Obligatoria

### ⚠️ SIEMPRE después de modificaciones de código

#### 1. Ejecutar Tests
```bash
make test
# o
pytest --cov=cercalia tests/
```

**Requisitos:**
- ✅ Todos los 172 tests deben pasar
- ✅ Cobertura no debe bajar
- ✅ Sin warnings de pytest

#### 2. Ejecutar Examples
```bash
# Ejecutar TODOS los ejemplos
cd examples
python3 geocoding.py
python3 reversegeocoding.py
python3 routing.py
python3 suggest.py
python3 poi.py
python3 isochrone.py
python3 proximity.py
python3 geofencing.py
python3 geoment.py
python3 snaptoroad.py
python3 staticmaps.py
python3 main.py
```

**Requisitos:**
- ✅ Sin errores de ejecución
- ✅ Resultados coherentes
- ✅ Sin type errors

#### 3. Lint + Type Check
```bash
make lint
# o
ruff check .
mypy .
```

**Requisitos:**
- ✅ Sin errores de ruff
- ✅ Sin errores de mypy
- ✅ 100% type coverage

---

## Buenas Prácticas

### Documentación (PyDoc)

#### Docstrings Google-style OBLIGATORIOS

```python
def geocode(self, options: GeocodingOptions) -> list[GeocodingCandidate]:
    """
    Geocodifica una dirección usando la API de Cercalia.
    
    Soporta búsqueda estructurada (campos individuales) y libre (query).
    
    Args:
        options: Opciones de geocodificación con información de dirección
    
    Returns:
        Lista de candidatos que coinciden con la búsqueda
    
    Raises:
        CercaliaError: Si la API devuelve error o falla la conexión
    
    Example:
        >>> results = service.geocode(GeocodingOptions(
        ...     street="Gran Vía 1",
        ...     locality="Madrid",
        ...     country_code="ESP"
        ... ))
        >>> print(results[0].coord)
        Coordinate(lat=40.419, lng=-3.693)
    """
```

#### Module-level docstrings

```python
"""
Servicio de geocodificación para Cercalia SDK.

Proporciona geocodificación de direcciones, puntos kilométricos
y búsqueda de códigos postales.

Example:
    >>> from cercalia import GeocodingService, CercaliaConfig
    >>> config = CercaliaConfig(api_key="...")
    >>> service = GeocodingService(config)
"""
```

#### Field descriptions en Pydantic

```python
class Coordinate(BaseModel):
    """Coordenada geográfica con latitud y longitud."""
    
    lat: float = Field(..., description="Latitud en grados decimales [-90, 90]")
    lng: float = Field(..., description="Longitud en grados decimales [-180, 180]")
```

### Type Hints Estrictos

```python
# ✅ CORRECTO - Type hints modernos
def process(data: list[dict[str, Any]]) -> tuple[str, int] | None:
    items: list[str] = []
    mapping: dict[str, int] = {}
    
# ❌ INCORRECTO - Sintaxis antigua
from typing import Optional, List, Dict, Tuple
def process(data: List[Dict[str, Any]]) -> Optional[Tuple[str, int]]:
```

### Modelos Pydantic Bien Ajustados

```python
class GeocodingCandidate(BaseModel):
    """Candidato de geocodificación."""
    
    # SIEMPRE ConfigDict
    model_config = ConfigDict(
        populate_by_name=True,      # Aliases de campos
        use_enum_values=True,        # Serializar enums como valores
        exclude_none=True,           # ¡No devolver nulls!
        str_strip_whitespace=True,   # Limpiar strings
        validate_assignment=True,    # Validar en asignación
    )
    
    # Campos requeridos sin default
    id: str
    name: str
    coord: Coordinate
    
    # Campos opcionales (pueden ser None)
    locality: str | None = None
    locality_code: str | None = None
    
    # Validators si es necesario
    @field_validator('id')
    @classmethod
    def validate_id(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("ID no puede estar vacío")
        return v.strip()
```

### Gestión de Errores

```python
from cercalia.utils.retry import retry_with_backoff
from cercalia.types.common import CercaliaError

class MyService(CercaliaClient):
    
    @retry_with_backoff(max_retries=3, initial_delay=1.0)
    def my_method(self, options: MyOptions) -> MyResult:
        """Método con retry automático."""
        try:
            params = self._build_params(options)
            response = self._request(params, "my_operation")
            return self._parse_response(response)
        except requests.RequestException as e:
            raise CercaliaError(f"Error en petición: {e}") from e
```

### Logging

```python
from cercalia.utils.logger import get_logger

logger = get_logger(__name__)

def my_function() -> None:
    logger.debug("Iniciando operación")
    logger.info("Procesando datos")
    logger.warning("Condición inesperada")
    logger.error("Error procesando", exc_info=True)
```

---

## Comandos Útiles

### Instalación

```bash
# Entorno virtual
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Instalación editable con dev deps
make install
# o
pip install -e ".[dev]"
```

### Testing

```bash
# Todos los tests con cobertura
make test

# Tests específicos
pytest tests/test_geocoding_service.py -v

# Con debug output
pytest -v -s tests/

# Cobertura detallada
pytest --cov=cercalia --cov-report=html tests/
# Ver en: htmlcov/index.html
```

### Linting y Formatting

```bash
# Lint completo (ruff + mypy)
make lint

# Solo ruff check
ruff check .

# Solo mypy
mypy .

# Auto-format
make format
# o
ruff format .
```

### Build y Publish

```bash
# Build distributions
make build
# Genera: dist/cercalia_sdk-1.0.0.tar.gz + .whl

# Limpiar artifacts
make clean

# Publish a PyPI (requiere credenciales)
export TWINE_USERNAME=__token__
export TWINE_PASSWORD=pypi-...
make publish
```

### Ejemplos

```bash
# Desde directorio raíz
cd examples
python3 main.py           # Workflow completo
python3 geocoding.py      # Solo geocodificación
python3 routing.py        # Solo routing

# Con debug
CERCALIA_DEBUG=true python3 geocoding.py
```

### Configuración

```bash
# Variables de entorno
export CERCALIA_API_KEY="your-key"
export CERCALIA_BASE_URL="https://lb.cercalia.com/services/v2/json"
export CERCALIA_DEBUG="true"

# Luego en Python
from cercalia import get_config
config = get_config()
```

---

## Prompt de Buenas Prácticas

Cuando trabajes en este proyecto, sigue este prompt mental:

### 🎯 Checklist Pre-Modificación

- [ ] He leído las **Reglas de Oro**
- [ ] Entiendo qué servicio/modelo voy a modificar
- [ ] He revisado el código existente similar
- [ ] Conozco los tests relacionados

### 🎯 Checklist Durante Modificación

- [ ] **Type hints** en todas las funciones/variables
- [ ] **Docstrings** Google-style completos
- [ ] **Field descriptions** en modelos Pydantic
- [ ] `exclude_none=True` en ConfigDict
- [ ] Sin valores fallback (usar `| None`)
- [ ] Pares nombre+código juntos
- [ ] Usar `locality` no `city`
- [ ] Logging apropiado
- [ ] Error handling con CercaliaError

### 🎯 Checklist Post-Modificación (OBLIGATORIO)

- [ ] ✅ `make test` → Todos los tests pasan
- [ ] ✅ `make lint` → Sin errores ruff/mypy
- [ ] ✅ Ejemplos relacionados ejecutados sin errores
- [ ] ✅ Documentación actualizada si es necesario
- [ ] ✅ Types validados (mypy strict)

### 🎯 Normas de Código

**Python Style:**
- Line length: 100 caracteres (ruff config)
- Imports ordenados (ruff I rules)
- PEP 8 naming conventions
- Type hints obligatorios (mypy strict)

**Testing:**
- Integration tests con API real
- Fixtures para config y servicios
- Assertions claras
- Coverage >90%

**Commits:**
- Mensajes descriptivos
- Scope claro (feat/fix/docs/test/refactor)
- Atomic commits


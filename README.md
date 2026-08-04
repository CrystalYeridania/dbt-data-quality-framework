# dbt-data-quality-framework

Mini proyecto para aprender data testing desde cero usando:

- Git y GitHub
- dbt Core
- DuckDB
- Pruebas genéricas de dbt
- Pruebas SQL personalizadas
- Validación de reglas de negocio

## Caso de negocio

Una tienda recibe datos de clientes, productos y órdenes. El objetivo es construir
un modelo de ventas confiable y detectar problemas de calidad antes de que lleguen
a un dashboard.

## Ejecutar el proyecto

```bash
python -m venv .venv
```

Activar el entorno:

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Validar conexión:

```bash
dbt debug --profiles-dir .
```

Cargar datos y ejecutar modelos:

```bash
dbt seed --profiles-dir .
dbt run --profiles-dir .
```

Ejecutar pruebas:

```bash
dbt test --profiles-dir .
```

Ejecutar todo:

```bash
dbt build --profiles-dir .
```

## Aprendizajes

1. Validar claves primarias.
2. Detectar valores nulos.
3. Validar relaciones entre tablas.
4. Restringir valores permitidos.
5. Probar reglas de negocio con SQL.
6. Investigar y corregir fallos de datos.

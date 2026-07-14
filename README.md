# VALVER PnP STUDIO

VALVER PnP STUDIO es una aplicación de escritorio industrial para convertir diseños vectoriales de electrónica impresa e IME en coordenadas Pick & Place.

## Estado

MVP funcional inicial refactorizado: paquete instalable, interfaz PySide6, apertura de PDF/AI compatible con PDF, importación estructural SVG, biblioteca Valver editable en JSON, creación manual de componentes, origen, proyecto `.valverpnp`, validaciones, detección geométrica inicial y exportación CSV genérica. La detección automática avanzada queda preparada para la siguiente fase semiautomática.

## Instalación

### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
python -m valver_pnp
pytest
ruff check .
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
python -m valver_pnp
pytest
ruff check .
```

## Uso básico

1. Abra la aplicación con `python -m valver_pnp`.
2. Use **Abrir** para seleccionar PDF, AI compatible con PDF o SVG.
3. Use **Definir origen** y haga clic en el diseño.
4. Seleccione un componente de la biblioteca Valver en el panel izquierdo.
5. Pulse **Crear componente** y haga clic en la zona de colocación.
6. Edite designador, X, Y, rotación, valor, feeder, pitch, boquilla y polaridad en el panel derecho.
7. Guarde el proyecto como `.valverpnp`.
8. Exporte un CSV genérico.

## Apertura AI/PDF/SVG

PDF y AI compatible con PDF se abren con PyMuPDF. Si un `.ai` no es compatible con PDF, debe guardarse desde Illustrator con “Crear archivo compatible con PDF” o usarse el PDF equivalente. SVG tiene importador estructural inicial y se ampliará la previsualización vectorial completa en la fase siguiente.

## Biblioteca de componentes Valver

Incluye Nichia NSSW146AT-V1, Nichia NSSW088BT y familias Panasonic ERJ 0402/0603/0805. Las boquillas personalizadas y provisionales no se marcan como validadas sin ensayo físico.

## LEDs Nichia

Para NSSW146AT-V1 se registra advertencia sobre resina emisora blanda y necesidad de validar vacío, presión, altura y geometría de boquilla. Para NSSW088BT se registra que es LED de emisión lateral y que no debe tocarse la ventana óptica lateral.

## Resistencias Panasonic

Se incluyen perfiles de familia ERJ para 0402, 0603 y 0805. El valor es editable y existe una utilidad conservadora para proponer valores desde MPN Panasonic ERJ, siempre con confirmación requerida del usuario/datasheet.

## Origen y coordenadas

El sistema usa coordenadas en milímetros. Para documentos gráficos con Y positivo hacia abajo se aplica `y_mm = (origin_y - source_y) * scale_y` cuando `invert_y` está activo.

## Boquillas y validación

La biblioteca `nozzles.json` diferencia recomendaciones de NeoDen, recomendaciones/propuestas de componente, estados provisionales y perfiles custom que requieren fabricación o validación.

## Exportación CSV

El exportador genérico incluye columnas industriales extendidas: designador, centro X/Y, rotación, footprint, fabricante, MPN, valor, feeder, boquilla, alturas, reconocimiento, polaridad y comentarios.

## Limitaciones NeoDen YY1

No se inventa el formato definitivo de NeoDen YY1. Existe una plantilla JSON editable marcada como experimental. Cuando Valver disponga de un CSV real generado por “Add New” en la máquina, se añadirá como fixture y se adaptará el exportador.

## Seguridad de operación

Antes de montar: probar con Step, comprobar origen, fiduciales, polaridad, rotaciones, alturas, feeders y boquillas. En LEDs Nichia evitar presión sobre superficies ópticas y mantener cubierta cerrada durante montaje.

## Próximas fases

Detección semiautomática de candidatos, selección múltiple, panelizado, exportador NeoDen validado con fixture real, detección radial del logo BMW y gestión de parámetros validados de máquina.

# Actualización: Impresión de Boletos

Se ha reemplazado la funcionalidad de "Descargar PDF" por una opción de **"Imprimir Boleto"** directa.

## ¿Por qué este cambio?
1.  **Fidelidad Visual:** La impresión directa desde el navegador conserva el 100% del diseño original (colores, fuentes, marcas de agua), mientras que el generador de PDF tenía limitaciones técnicas con ciertos estilos modernos.
2.  **Facilidad de Uso:** Es más rápido para el usuario imprimir directamente o "Guardar como PDF" desde el cuadro de diálogo del navegador.
3.  **Compatibilidad:** Funciona en todos los dispositivos y navegadores modernos sin depender de librerías externas complejas.

## Cómo funciona
1.  En la página de confirmación, el usuario verá un botón **"Imprimir Boleto"**.
2.  Al hacer clic, se abre automáticamente la ventana de impresión del sistema.
3.  El sistema está configurado para **ocultar** automáticamente:
    *   Menús de navegación
    *   Botones
    *   Encabezados y pies de página del sitio
4.  **Solo se imprime el boleto**, limpio y profesional.

## Archivos Modificados
*   `tourism/templates/tourism/booking_confirmation.html`: Se eliminó el botón PDF y se agregaron estilos de impresión (`@media print`) para limpiar la vista.

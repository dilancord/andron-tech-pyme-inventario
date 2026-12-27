/**
 * Control de Inventario y Alertas de Stock Bajo — Andron Tech
 * Uso: Pegar en Google Sheets > Extensiones > Apps Script
 */
function revisarStockBajo() {
  const hoja = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
  const datos = hoja.getDataRange().getValues();
  let alertas = [];

  // Empieza en 1 para saltar la fila de encabezados
  for (let i = 1; i < datos.length; i++) {
    const producto = datos[i][0];
    if (!producto) continue; // Ignora filas vacías

    const cantidad = Number(datos[i][1]);
    const minimo = Number(datos[i][2]);
    const celdaEstado = hoja.getRange(i + 1, 5);

    if (cantidad <= minimo) {
      celdaEstado.setValue("⚠️ REABASTECER").setBackground("#f4cccc");
      alertas.push(`- ${producto}: quedan ${cantidad} (mínimo: ${minimo})`);
    } else {
      celdaEstado.setValue("OK").setBackground("#d9ead3");
    }
  }

  if (alertas.length > 0) {
    const correo = Session.getActiveUser().getEmail();
    MailApp.sendEmail({
      to: correo,
      subject: "Andron Tech - Alerta de Stock Bajo",
      body:
        "Hola,\n\nLos siguientes productos necesitan reposición:\n\n" +
        alertas.join("\n") +
        "\n\n--\nReporte automático generado por Andron Tech."
    });
  }
}

/**
 * Crea un menú personalizado dentro de Google Sheets para ejecutarlo con un clic.
 */
function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu("Andron Tech")
    .addItem("Revisar stock bajo", "revisarStockBajo")
    .addToUi();
}

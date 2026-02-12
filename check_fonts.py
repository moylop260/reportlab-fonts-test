from reportlab.graphics.barcode import createBarcodeDrawing


bc = createBarcodeDrawing('Code128', value='TEST', width=200, height=50)
png_data = bc.asString('png')
print("generated correctly!")

"""Run python docs/ddd/diagram.py after installing reportlab."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

OUTPUT = Path(__file__).resolve().parents[1] / "UML.pdf"
INK, TEAL, BLUE = "#132D48", "#007669", "#275DA7"


def draw(pdf, text, x, y, size=12, color=INK, bold=False):
    pdf.setFillColor(HexColor(color))
    pdf.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    pdf.drawString(x, y, text)


def box(pdf, x, y, title, rows, color):
    pdf.setFillColor(HexColor("#EDF3F7"))
    pdf.rect(x, y, 200, 154, fill=1, stroke=0)
    pdf.setFillColor(HexColor(color))
    pdf.rect(x, y+118, 200, 36, fill=1, stroke=0)
    draw(pdf, title, x+12, y+130, 15, "#FFFFFF", True)
    for i, row in enumerate(rows):
        draw(pdf, row, x+12, y+96-i*19)


def generate():
    pdf = Canvas(str(OUTPUT), pagesize=(900, 600), invariant=1)
    pdf.setTitle("MiniOrder | Domain model and architecture")
    pdf.setStrokeColor(HexColor(INK))
    pdf.setLineWidth(1.6)
    draw(pdf, "MINIORDER    /    SOFTWARE ENGINEERING LAB                                      01   DOMAIN MODEL", 46, 550, 13, TEAL, True)
    draw(pdf, "From a single product to multiple order lines", 46, 490, 28, INK, True)
    draw(pdf, "Proposed UML class diagram   /   The filled diamond marks ownership. Numbers indicate multiplicity.", 46, 456, 14)
    box(pdf, 46, 228, "Order", ["id: int", "status: str", "total_price: int"], BLUE)
    box(pdf, 350, 228, "OrderItem", ["product_id: int", "quantity: int", "unit_price: int"], TEAL)
    box(pdf, 654, 228, "Product", ["id: int", "name: str", "price: int", "stock: int"], BLUE)
    pdf.line(246, 307, 350, 307)
    pdf.line(550, 307, 654, 307)
    path = pdf.beginPath()
    path.moveTo(246, 307)
    for point in [(257,313),(268,307),(257,301)]:
        path.lineTo(*point)
    path.close()
    pdf.setFillColor(HexColor(INK))
    pdf.drawPath(path, fill=1)
    for x, label in [(251,"1"), (319,"1..*"), (557,"0..*"), (638,"1")]:
        draw(pdf, label, x, 323)
    draw(pdf, "CURRENT API", 46, 163, 13, BLUE, True)
    draw(pdf, "Each order stores product_id and quantity directly. OrderItem is a design proposal.", 46, 138, 14)
    draw(pdf, "PRICE SNAPSHOT", 46, 91, 13, TEAL, True)
    draw(pdf, "Two notebooks and one pencil would cost 2 x 50,000 + 1 x 10,000 = 110,000 at purchase time.", 46, 66, 14)
    pdf.showPage()
    draw(pdf, "MINIORDER    /    SOFTWARE ENGINEERING LAB                                      02   ARCHITECTURE", 46, 550, 13, TEAL, True)
    draw(pdf, "How POST /orders works today", 46, 490, 28, INK, True)
    draw(pdf, "One FastAPI process   /   Arrows show local function calls.", 46, 455, 14)
    box(pdf,46,232,"API  /  main.py",["OrderRequest","quantity >= 1","add_order()","Map errors to HTTP"],BLUE)
    box(pdf,350,232,"Orders  /  orders.py",["create_order()","Check stock","Calculate total","Append to ORDERS"],TEAL)
    box(pdf,654,232,"Catalog  /  catalog.py",["find_product()","Read PRODUCTS","Return product or None"],BLUE)
    for x, name in [(246,"create_order"),(550,"find_product")]:
        draw(pdf,name,x+13,324,11)
        pdf.line(x,307,x+104,307)
        for dy in [-6,6]:
            pdf.line(x+94,307+dy,x+104,307)
    draw(pdf, "201   CREATED", 46, 165, 13, TEAL, True)
    draw(pdf, "The order stays in process memory. Stock is checked but never decremented.",46,140,14)
    draw(pdf, "REJECTED REQUESTS",46,91,13,BLUE,True)
    draw(pdf, "422   Invalid quantity                404   Unknown product                400   Insufficient stock",46,66,14)
    pdf.save()


if __name__ == "__main__":
    generate()

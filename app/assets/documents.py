from datetime import datetime
from io import BytesIO
from pathlib import Path
from zoneinfo import ZoneInfo

import segno
from fpdf import FPDF
from jinja2 import Environment, FileSystemLoader

from app.core.config import settings
from app.models import Purchase, Ticket

ASSETS = Path(__file__).parents[1] / "assets"
TEMPLATES = Environment(loader=FileSystemLoader(ASSETS), autoescape=True)


def local_time(moment: datetime) -> datetime:
    return moment.astimezone(ZoneInfo("Europe/Chisinau"))


def make_email(purchase: Purchase) -> str:
    screening = purchase.tickets[0].screening
    return TEMPLATES.get_template("email.html").render(
        cinema=settings.cinema_name,
        purchase=purchase,
        screening=screening,
        starts_at=local_time(screening.starts_at),
    )


class TicketPdf:
    """One page per ticket: TicketPdf(purchase).build()"""

    FONT = ASSETS / "DejaVuSans.ttf"  # fonturile din fpdf2 nu au ă, ș, ț
    DARK = (20, 22, 34)
    GOLD = (245, 190, 65)
    WHITE = (255, 255, 255)

    def __init__(self, purchase: Purchase):
        self.purchase = purchase
        self.pdf = FPDF(format=(148, 210))

    def build(self) -> bytes:
        self._set_style()
        for ticket in self.purchase.tickets:
            self.pdf.add_page()
            self._add_header()
            self._add_qr(ticket)
            self._add_details(ticket)
        return bytes(self.pdf.output())

    def _set_style(self):
        self.pdf.add_font("DejaVu", fname=self.FONT)
        self.pdf.set_font("DejaVu")
        self.pdf.set_page_background(self.DARK)
        self.pdf.set_auto_page_break(False)

    def _add_header(self):
        self._write(10, 10, settings.cinema_name, size=20, color=self.GOLD)
        self._write(98, 12, "BILET ELECTRONIC", size=11, color=self.WHITE)

    def _add_qr(self, ticket: Ticket):
        image = BytesIO()
        segno.make(ticket.code, micro=False).save(image, kind="png", scale=10)
        self.pdf.set_fill_color(self.WHITE)
        self.pdf.rect(10, 26, 128, 72, style="F")
        self.pdf.image(image, x=43, y=31, w=62)

    def _add_details(self, ticket: Ticket):
        screening = ticket.screening
        starts_at = local_time(screening.starts_at)
        self._add_field(12, 106, "Film", screening.movie.title)
        self._add_field(12, 128, "Data", f"{starts_at:%d.%m.%Y}")
        self._add_field(56, 128, "Ora", f"{starts_at:%H:%M}")
        self._add_field(100, 128, "Sala", screening.hall.name)
        self._add_field(12, 146, "Rând", str(ticket.row))
        self._add_field(56, 146, "Loc", str(ticket.seat))
        self._add_field(100, 146, "Preț", f"{screening.price} MDL")
        self._add_field(12, 170, "Comanda", str(self.purchase.id))

    def _add_field(self, x: int, y: int, label: str, value: str):
        self._write(x, y, label, size=9, color=self.GOLD)
        self._write(x, y + 5, value, size=13, color=self.WHITE)

    def _write(self, x: int, y: int, text: str, size: int, color: tuple):
        self.pdf.set_xy(x, y)
        self.pdf.set_font_size(size)
        self.pdf.set_text_color(color)
        self.pdf.multi_cell(w=138 - x, text=text, align="L")

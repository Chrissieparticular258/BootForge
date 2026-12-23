"""Crisp HiDPI vector icons rendered with QPainter for BootForge Windows PyQt6 UI.

Uses pure QPainter geometry on 2x device-pixel-ratio QPixmaps so icons stay razor sharp
at any Windows DPI scale with zero external QtSvg or font-emoji dependencies.
"""

from __future__ import annotations

from pathlib import Path

from PyQt6.QtCore import QPointF, QRectF, Qt
from PyQt6.QtGui import QColor, QIcon, QPainter, QPainterPath, QPen, QPixmap

from bootforge_win.theme import RESOURCE_ROOT


def _setup_pen(painter: QPainter, color: str, width: float = 1.85) -> None:
    pen = QPen(QColor(color))
    pen.setWidthF(width)
    pen.setCapStyle(Qt.PenCapStyle.RoundCap)
    pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
    painter.setPen(pen)
    painter.setBrush(Qt.BrushStyle.NoBrush)


def _draw_icon_path(name: str, p: QPainter, color: str) -> None:
    """Draw a Lucide-style monoline icon in a 24x24 logical coordinate space."""
    _setup_pen(p, color)

    if name == "usb":
        # Stylized USB flash drive
        p.drawRoundedRect(QRectF(7.5, 3.0, 9.0, 5.5), 1.0, 1.0)
        p.drawRoundedRect(QRectF(6.0, 8.5, 12.0, 12.5), 2.5, 2.5)
        p.drawLine(QPointF(10.0, 5.2), QPointF(10.0, 6.4))
        p.drawLine(QPointF(14.0, 5.2), QPointF(14.0, 6.4))
        p.drawLine(QPointF(12.0, 12.0), QPointF(12.0, 17.5))
        p.drawEllipse(QPointF(12.0, 18.0), 0.7, 0.7)

    elif name == "disc":
        p.drawEllipse(QPointF(12.0, 12.0), 9.0, 9.0)
        p.drawEllipse(QPointF(12.0, 12.0), 2.8, 2.8)
        p.drawArc(QRectF(6.5, 6.5, 11.0, 11.0), 30 * 16, 65 * 16)

    elif name == "layers":
        top = QPainterPath()
        top.moveTo(12.0, 3.5)
        top.lineTo(20.5, 8.0)
        top.lineTo(12.0, 12.5)
        top.lineTo(3.5, 8.0)
        top.closeSubpath()
        p.drawPath(top)

        mid = QPainterPath()
        mid.moveTo(3.5, 12.5)
        mid.lineTo(12.0, 17.0)
        mid.lineTo(20.5, 12.5)
        p.drawPath(mid)

        bot = QPainterPath()
        bot.moveTo(3.5, 16.5)
        bot.lineTo(12.0, 21.0)
        bot.lineTo(20.5, 16.5)
        p.drawPath(bot)

    elif name == "wrench":
        p.drawLine(QPointF(7.2, 16.8), QPointF(14.3, 9.7))
        path = QPainterPath()
        path.moveTo(14.3, 9.7)
        path.cubicTo(13.6, 7.6, 14.3, 5.2, 16.1, 4.0)
        path.lineTo(18.0, 5.9)
        path.lineTo(16.1, 7.9)
        path.lineTo(18.1, 9.9)
        path.lineTo(20.0, 7.9)
        path.cubicTo(19.6, 10.1, 17.7, 11.5, 15.5, 11.0)
        p.drawPath(path)
        p.drawEllipse(QPointF(6.2, 17.8), 2.3, 2.3)

    elif name == "download":
        p.drawLine(QPointF(12.0, 4.0), QPointF(12.0, 14.5))
        p.drawLine(QPointF(7.5, 10.5), QPointF(12.0, 15.0))
        p.drawLine(QPointF(16.5, 10.5), QPointF(12.0, 15.0))
        tray = QPainterPath()
        tray.moveTo(4.0, 15.5)
        tray.lineTo(4.0, 18.5)
        tray.quadTo(4.0, 20.0, 5.5, 20.0)
        tray.lineTo(18.5, 20.0)
        tray.quadTo(20.0, 20.0, 20.0, 18.5)
        tray.lineTo(20.0, 15.5)
        p.drawPath(tray)

    elif name == "terminal":
        p.drawRoundedRect(QRectF(3.0, 4.5, 18.0, 15.0), 2.5, 2.5)
        p.drawLine(QPointF(7.0, 9.5), QPointF(10.0, 12.2))
        p.drawLine(QPointF(10.0, 12.2), QPointF(7.0, 14.8))
        p.drawLine(QPointF(12.0, 14.8), QPointF(16.8, 14.8))

    elif name == "moon":
        path = QPainterPath()
        path.moveTo(19.5, 14.3)
        path.cubicTo(18.2, 17.8, 14.6, 20.2, 10.6, 19.7)
        path.cubicTo(6.6, 19.1, 3.8, 15.6, 4.1, 11.5)
        path.cubicTo(4.4, 7.6, 7.4, 4.5, 11.3, 4.0)
        path.cubicTo(9.8, 6.2, 9.9, 9.2, 11.7, 11.3)
        path.cubicTo(13.6, 13.5, 16.7, 14.4, 19.5, 14.3)
        p.drawPath(path)

    elif name == "sun":
        p.drawEllipse(QPointF(12.0, 12.0), 4.2, 4.2)
        for dx, dy in (
            (0, -1), (0, 1), (-1, 0), (1, 0),
            (-0.71, -0.71), (0.71, -0.71), (-0.71, 0.71), (0.71, 0.71),
        ):
            p.drawLine(QPointF(12.0 + dx * 6.8, 12.0 + dy * 6.8), QPointF(12.0 + dx * 9.2, 12.0 + dy * 9.2))

    elif name == "settings":
        p.drawEllipse(QPointF(12.0, 12.0), 3.2, 3.2)
        p.drawEllipse(QPointF(12.0, 12.0), 6.8, 6.8)
        for dx, dy in (
            (0, -1), (0, 1), (-1, 0), (1, 0),
            (-0.71, -0.71), (0.71, -0.71), (-0.71, 0.71), (0.71, 0.71),
        ):
            p.drawLine(QPointF(12.0 + dx * 7.2, 12.0 + dy * 7.2), QPointF(12.0 + dx * 9.5, 12.0 + dy * 9.5))

    elif name == "refresh":
        p.drawArc(QRectF(4.2, 4.2, 15.6, 15.6), 40 * 16, 290 * 16)
        p.drawLine(QPointF(15.2, 4.0), QPointF(18.9, 6.5))
        p.drawLine(QPointF(18.9, 6.5), QPointF(15.0, 8.7))

    elif name == "update":
        p.drawEllipse(QPointF(12.0, 12.0), 9.0, 9.0)
        p.drawLine(QPointF(12.0, 16.0), QPointF(12.0, 8.2))
        p.drawLine(QPointF(8.6, 11.4), QPointF(12.0, 8.0))
        p.drawLine(QPointF(15.4, 11.4), QPointF(12.0, 8.0))

    elif name == "info":
        p.drawEllipse(QPointF(12.0, 12.0), 9.0, 9.0)
        p.drawLine(QPointF(12.0, 11.0), QPointF(12.0, 16.2))
        p.setBrush(QColor(color))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawEllipse(QPointF(12.0, 7.8), 1.15, 1.15)

    elif name == "warning":
        tri = QPainterPath()
        tri.moveTo(12.0, 3.6)
        tri.lineTo(20.6, 19.2)
        tri.lineTo(3.4, 19.2)
        tri.closeSubpath()
        p.drawPath(tri)
        p.drawLine(QPointF(12.0, 9.5), QPointF(12.0, 14.0))
        p.setBrush(QColor(color))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawEllipse(QPointF(12.0, 16.8), 1.05, 1.05)

    elif name == "close":
        p.drawLine(QPointF(6.5, 6.5), QPointF(17.5, 17.5))
        p.drawLine(QPointF(17.5, 6.5), QPointF(6.5, 17.5))

    elif name == "check_circle":
        p.drawEllipse(QPointF(12.0, 12.0), 9.0, 9.0)
        p.drawLine(QPointF(8.0, 12.2), QPointF(10.8, 15.0))
        p.drawLine(QPointF(10.8, 15.0), QPointF(16.2, 9.2))

    elif name == "x_circle":
        p.drawEllipse(QPointF(12.0, 12.0), 9.0, 9.0)
        p.drawLine(QPointF(9.0, 9.0), QPointF(15.0, 15.0))
        p.drawLine(QPointF(15.0, 9.0), QPointF(9.0, 15.0))

    elif name == "bulb":
        p.drawArc(QRectF(6.2, 3.4, 11.6, 11.6), -40 * 16, 260 * 16)
        p.drawLine(QPointF(9.5, 14.5), QPointF(9.5, 16.8))
        p.drawLine(QPointF(14.5, 14.5), QPointF(14.5, 16.8))
        p.drawLine(QPointF(9.2, 16.8), QPointF(14.8, 16.8))
        p.drawLine(QPointF(9.8, 19.6), QPointF(14.2, 19.6))

    elif name == "windows":
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor(color))
        p.drawRoundedRect(QRectF(3.5, 3.5, 7.6, 7.6), 1.0, 1.0)
        p.drawRoundedRect(QRectF(12.9, 3.5, 7.6, 7.6), 1.0, 1.0)
        p.drawRoundedRect(QRectF(3.5, 12.9, 7.6, 7.6), 1.0, 1.0)
        p.drawRoundedRect(QRectF(12.9, 12.9, 7.6, 7.6), 1.0, 1.0)

    elif name == "linux":
        # Clean monochrome OS/kernel terminal badge
        p.drawRoundedRect(QRectF(3.5, 4.0, 17.0, 16.0), 3.0, 3.0)
        p.drawLine(QPointF(7.5, 9.5), QPointF(10.5, 12.0))
        p.drawLine(QPointF(10.5, 12.0), QPointF(7.5, 14.5))
        p.drawLine(QPointF(12.5, 14.5), QPointF(16.5, 14.5))

    elif name == "folder":
        fp = QPainterPath()
        fp.moveTo(3.0, 7.0)
        fp.quadTo(3.0, 5.5, 4.5, 5.5)
        fp.lineTo(9.5, 5.5)
        fp.lineTo(11.5, 8.0)
        fp.lineTo(19.5, 8.0)
        fp.quadTo(21.0, 8.0, 21.0, 9.5)
        fp.lineTo(21.0, 17.5)
        fp.quadTo(21.0, 19.0, 19.5, 19.0)
        fp.lineTo(4.5, 19.0)
        fp.quadTo(3.0, 19.0, 3.0, 17.5)
        fp.closeSubpath()
        p.drawPath(fp)

    elif name == "plus":
        p.drawLine(QPointF(12.0, 5.0), QPointF(12.0, 19.0))
        p.drawLine(QPointF(5.0, 12.0), QPointF(19.0, 12.0))

    elif name == "trash":
        p.drawLine(QPointF(4.5, 6.5), QPointF(19.5, 6.5))
        p.drawLine(QPointF(9.0, 6.5), QPointF(9.5, 4.2))
        p.drawLine(QPointF(9.5, 4.2), QPointF(14.5, 4.2))
        p.drawLine(QPointF(14.5, 4.2), QPointF(15.0, 6.5))
        p.drawRoundedRect(QRectF(6.5, 6.5, 11.0, 13.5), 1.5, 1.5)
        p.drawLine(QPointF(10.0, 10.5), QPointF(10.0, 16.5))
        p.drawLine(QPointF(14.0, 10.5), QPointF(14.0, 16.5))

    elif name == "play":
        tri = QPainterPath()
        tri.moveTo(7.5, 5.5)
        tri.lineTo(18.5, 12.0)
        tri.lineTo(7.5, 18.5)
        tri.closeSubpath()
        p.setBrush(QColor(color))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawPath(tri)

    elif name == "shield":
        sp = QPainterPath()
        sp.moveTo(12.0, 3.5)
        sp.lineTo(19.5, 6.5)
        sp.cubicTo(19.5, 12.5, 17.0, 17.5, 12.0, 20.5)
        sp.cubicTo(7.0, 17.5, 4.5, 12.5, 4.5, 6.5)
        sp.closeSubpath()
        p.drawPath(sp)
        p.drawLine(QPointF(9.0, 12.0), QPointF(11.1, 14.1))
        p.drawLine(QPointF(11.1, 14.1), QPointF(15.2, 9.8))


def make_vector_pixmap(name: str, color: str = "#E2E8F0", size: int = 20) -> QPixmap:
    """Render a crisp 2x DPR QPixmap for use in QLabel or QIcon."""
    dpr = 2
    pm = QPixmap(size * dpr, size * dpr)
    pm.setDevicePixelRatio(dpr)
    pm.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pm)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    scale = size / 24.0
    painter.scale(scale, scale)
    _draw_icon_path(name, painter, color)
    painter.end()
    return pm


def make_vector_icon(name: str, color: str = "#E2E8F0", size: int = 18) -> QIcon:
    """Build a crisp QIcon from our vector path library."""
    return QIcon(make_vector_pixmap(name, color=color, size=size))


def load_brand_pixmap(size: int = 24) -> QPixmap:
    """Load BootForge's official brand logo PNG/ICO cleanly scaled."""
    for candidate in (RESOURCE_ROOT / "assets" / "icon.png", RESOURCE_ROOT / "assets" / "icon.ico"):
        if Path(candidate).is_file():
            pm = QPixmap(str(candidate))
            if not pm.isNull():
                return pm.scaled(
                    size,
                    size,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
    return make_vector_pixmap("usb", color="#3B82F6", size=size)

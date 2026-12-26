"""Appearance settings for the Qt Widgets build."""

from PyQt6.QtCore import QEvent, Qt, QSize, QPropertyAnimation, QEasingCurve
from PyQt6.QtGui import QColor, QPainter, QPen
from PyQt6.QtWidgets import (
    QButtonGroup, QDialog, QFrame, QGridLayout, QHBoxLayout, QLabel,
    QPushButton, QScrollArea, QSizePolicy, QVBoxLayout, QWidget,
)

from core.i18n import I18nManager
from core.icons import get_tabler_icon
from core.theme import ACCENT_DEFINITIONS, TONES, ThemeManager


class ColorButton(QPushButton):
    outline_ink = None

    def paintEvent(self, event):
        super().paintEvent(event)
        if self.isChecked() and self.outline_ink is not None:
            painter = QPainter(self)
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            painter.setPen(QPen(QColor(self.outline_ink), 1))
            painter.drawRoundedRect(self.rect().adjusted(3, 3, -3, -3), 5, 5)


class Choices(QWidget):
    def __init__(self, label, options, columns, selected, change, theme=False):
        super().__init__()
        self.setAccessibleName(label)
        self.columns = columns
        self.change = change
        self.theme = theme
        self.group = QButtonGroup(self)
        self.buttons = {}
        layout = QGridLayout(self)
        layout.setContentsMargins(4 if theme else 0, 4 if theme else 0, 4 if theme else 0, 4 if theme else 0)
        layout.setSpacing(0 if theme else 6)
        self.setProperty("themeSegments", theme)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, theme)
        if theme:
            self.indicator = QFrame(self)
            self.indicator.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
            self.slide = QPropertyAnimation(self.indicator, b"geometry", self)
            self.slide.setDuration(150)
            self.slide.setEasingCurve(QEasingCurve.Type.OutCubic)
        for index, (key, title) in enumerate(options):
            tile = QPushButton(title) if theme else ColorButton(title)
            tile.setAutoDefault(False)
            tile.setCheckable(True)
            tile.setCursor(Qt.CursorShape.PointingHandCursor)
            tile.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
            tile.setMinimumHeight(28 if theme else 44)
            tile.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Fixed)
            tile.setAccessibleName(f"{label} · {title}")
            tile.installEventFilter(self)
            self.group.addButton(tile, index)
            self.buttons[key] = tile
            layout.addWidget(tile, index // columns, index % columns)
            layout.setColumnStretch(index % columns, 1)
            tile.clicked.connect(lambda _, value=key: change(value))
        self.set_value(selected)

    def set_value(self, key):
        selected = self.buttons[key]
        if self.theme and self.indicator.geometry() != selected.geometry() and self.isVisible():
            self.slide.stop()
            self.slide.setStartValue(self.indicator.geometry())
            self.slide.setEndValue(selected.geometry())
            self.slide.start()
        selected.setChecked(True)
        if not any(tile.hasFocus() for tile in self.buttons.values()):
            self.set_tab_stop(selected)

    def set_tab_stop(self, active):
        for tile in self.buttons.values():
            tile.setFocusPolicy(Qt.FocusPolicy.StrongFocus if tile is active else Qt.FocusPolicy.ClickFocus)

    def eventFilter(self, tile, event):
        if self.theme and tile.isChecked() and event.type() in (QEvent.Type.Resize, QEvent.Type.Move, QEvent.Type.Show):
            self.slide.stop()
            self.indicator.setGeometry(tile.geometry())
        if event.type() == QEvent.Type.FocusIn:
            self.set_tab_stop(tile)
        if event.type() == QEvent.Type.KeyPress:
            keys = Qt.Key
            key = event.key()
            direction = -1 if self.layoutDirection() == Qt.LayoutDirection.RightToLeft else 1
            offsets = {keys.Key_Left: -direction, keys.Key_Right: direction,
                       keys.Key_Up: -self.columns, keys.Key_Down: self.columns}
            if key in (keys.Key_Return, keys.Key_Enter):
                tile.click()
                return True
            if key in offsets or key in (keys.Key_Home, keys.Key_End):
                last = len(self.buttons) - 1
                if key == keys.Key_Home:
                    index = 0
                elif key == keys.Key_End:
                    index = last
                else:
                    index = max(0, min(last, self.group.id(tile) + offsets[key]))
                target = self.group.button(index)
                target.setFocus(Qt.FocusReason.TabFocusReason)
                if self.theme:
                    target.click()
                return True
        return super().eventFilter(tile, event)


class AppearanceDialog(QDialog):
    def __init__(self, parent):
        super().__init__(parent)
        self.manager = ThemeManager.get_instance()
        self.i18n = I18nManager.get_instance()
        tr = self.i18n.tr
        title = tr("settings.tab_appearance", "Appearance")
        self.setWindowTitle(title)
        self.resize(540, 410)
        self.setMinimumSize(420, 365)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(16, 16, 16, 16)
        header = QHBoxLayout()
        heading = QLabel(title)
        heading.setStyleSheet("font-size:24px;font-weight:600;")
        header.addWidget(heading, 1)
        close = QPushButton(tr("common.close", "Close"))
        close.setAutoDefault(False)
        close.clicked.connect(self.accept)
        header.addWidget(close)
        outer.addLayout(header)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        outer.addWidget(scroll, 1)
        self.panel = QFrame()
        self.panel.setObjectName("appearanceCard")
        scroll.setWidget(self.panel)
        content = QVBoxLayout(self.panel)
        content.setContentsMargins(12, 12, 12, 12)
        content.setSpacing(10)

        theme_label = tr("settings.theme_mode", "Color theme")
        row = QHBoxLayout()
        theme_caption = QLabel(theme_label)
        theme_caption.setWordWrap(True)
        theme_caption.setMinimumWidth(0)
        row.addWidget(theme_caption, 1)
        self.themes = Choices(theme_label, [("light", tr("settings.light", "Light")),
                                            ("dark", tr("settings.dark", "Dark"))],
                             2, self.mode, lambda mode: self.manager.set_theme(mode == "dark"), theme=True)
        self.themes.setFixedWidth(max(190, min(242, 8 + 2 * max(
            tile.fontMetrics().horizontalAdvance(tile.text()) + 28
            for tile in self.themes.buttons.values()
        ))))
        row.addWidget(self.themes)
        content.addLayout(row)
        accent_label = tr("settings.accent_color_title", "Accent color")
        tone_label = tr("settings.background_palette", "Undertone")
        self.accents = Choices(accent_label, [(name, name[5:]) for name in ACCENT_DEFINITIONS],
                               6, self.manager.accent_name, self.manager.set_accent)
        self.tones = Choices(tone_label, [(key, self.tone_name(tone)) for key, tone in TONES.items()],
                             4, self.manager.tone_id, self.manager.set_tone)
        for label, group in ((accent_label, self.accents), (tone_label, self.tones)):
            caption = QLabel(label)
            caption.setStyleSheet("font-size:14px;font-weight:600;")
            content.addWidget(caption)
            content.addWidget(group)

        content.addStretch(1)
        self.manager.add_listener(self.refresh)
        self.finished.connect(lambda _: self.manager.remove_listener(self.refresh))
        self.refresh()
        self.themes.buttons[self.mode].setFocus()

    @property
    def mode(self):
        return "dark" if self.manager.is_dark else "light"

    def tone_name(self, tone):
        if self.i18n.get_locale() == "ru_RU":
            return tone["ruDark" if self.manager.is_dark else "ruLight"]
        return self.i18n.tr(f"undertones.{tone['id']}.{self.mode}", tone[self.mode + "Name"])

    def refresh(self):
        c = self.manager.get_colors()
        self.panel.setStyleSheet(
            f"QFrame#appearanceCard {{background:{c.bg_surface};border:1px solid {c.border_subtle};border-radius:12px;}}"
        )
        mode = self.mode
        self.themes.set_value(mode)
        self.themes.setStyleSheet(f"QWidget[themeSegments=true]{{background:{c.bg_elevated};border-radius:8px;}}")
        self.themes.indicator.setStyleSheet(
            f"background:{c.bg_surface};border:1px solid {c.border_subtle};border-radius:6px;"
        )
        for name, icon in (("light", "sun"), ("dark", "moon")):
            tile = self.themes.buttons[name]
            tile.setIcon(get_tabler_icon(icon, c.text_primary, 18))
            tile.setIconSize(QSize(18, 18))
            tile.setStyleSheet(f"""
                QPushButton {{background:transparent;border:1px solid transparent;padding:2px;}}
                QPushButton:hover {{background:{c.bg_card};}}
                QPushButton:checked {{background:transparent;font-weight:600;}}
                QPushButton:focus {{border:2px solid {c.accent_text};}}
            """)

        self.accents.set_value(self.manager.accent_name)
        self.tones.set_value(self.manager.tone_id)
        for group, definitions, fill_key in ((self.accents, ACCENT_DEFINITIONS, mode + "Swatch"),
                                             (self.tones, TONES, mode)):
            for key, tile in group.buttons.items():
                value = definitions[key]
                fill, ink = value[fill_key], value[mode + "SwatchInk"]
                tile.outline_ink = ink
                title = key[5:] if group is self.accents else self.tone_name(value)
                limit = 7 if group is self.accents else 11
                tile.setText(title.replace(" ", "\n", 1) if len(title) > limit else title)
                tile.setAccessibleName(f"{group.accessibleName()} · {title}")
                tile.setToolTip(f"{title} · {fill}")
                tile.setStyleSheet(f"""
                    QPushButton {{background:{fill};color:{ink};border:1px solid {c.border_subtle};
                                  border-radius:8px;padding:2px;font-size:12px;}}
                    QPushButton:hover {{border-color:{ink};}}
                    QPushButton:checked {{border:2px solid {c.text_primary};font-weight:600;}}
                    QPushButton:focus {{border:3px solid {c.accent_text};}}
                """)

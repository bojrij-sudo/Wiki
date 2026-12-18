import re

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QSyntaxHighlighter, QTextCharFormat, QFont


class WikiHighlighter(QSyntaxHighlighter):
    RULES = [
        (r"^={1,6}\s*.*\s*={1,6}$", "heading"),      # заголовки
        (r"\[\[[^\[\]]+\]\]", "link"),                # [[ссылки]]
        (r"\{\{[^{}]+\}\}", "template"),              # {{шаблоны}}
        (r"'''''[^']+'''''", "bolditalic"),
        (r"'''[^']+'''", "bold"),
        (r"''[^']''", "italic"),
        (r"^[\*\#]+ .*", "list"),                     # списки
        (r"^\|.*", "table"),                          # строки таблиц
    ]

    def __init__(self, document):
        super().__init__(document)
        self.formats = {
            "heading": self._fmt(QColor("#c0392b"), bold=True),
            "link": self._fmt(QColor("#2980b9")),
            "template": self._fmt(QColor("#8e44ad")),
            "bold": self._fmt(bold=True),
            "italic": self._fmt(italic=True),
            "bolditalic": self._fmt(bold=True, italic=True),
            "list": self._fmt(QColor("#27ae60")),
            "table": self._fmt(QColor("#7f8c8d")),
        }

    @staticmethod
    def _fmt(color=None, bold=False, italic=False):
        f = QTextCharFormat()
        if color:
            f.setForeground(color)
        if bold:
            f.setFontWeight(QFont.Weight.Bold)
        if italic:
            f.setFontItalic(True)
        return f

    def highlightBlock(self, text):
        for pattern, name in self.RULES:
            for match in re.finditer(pattern, text):
                start, length = match.start(), match.end() - match.start()
                self.setFormat(start, length, self.formats[name])

import os

from PyQt6.QtGui import QKeySequence, QShortcut
from PyQt6.QtWidgets import (
    QFileDialog, QListWidget, QMainWindow, QPlainTextEdit,
    QSplitter, QStatusBar, QWidget,
)

from editor.highlighter import WikiHighlighter


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Wiki Editor")
        self.resize(1100, 700)

        self.wiki_dir = None
        self.current_file = None

        self.page_list = QListWidget()
        self.page_list.itemDoubleClicked.connect(self.open_page)

        self.editor = QPlainTextEdit()
        self.editor.setPlaceholderText("Откройте страницу из панели слева…")
        WikiHighlighter(self.editor.document())

        splitter = QSplitter()
        splitter.addWidget(self.page_list)
        splitter.addWidget(self.editor)
        splitter.setSizes([250, 850])
        self.setCentralWidget(splitter)

        self.status = QStatusBar()
        self.setStatusBar(self.status)
        self.status.showMessage("Вики не открыта")

        self._make_menu()
        self._make_shortcuts()

    def _make_menu(self):
        menu = self.menuBar().addMenu("&Файл")
        menu.addAction("Открыть папку вики…", self.open_wiki_dir)
        menu.addAction("Сохранить", self.save_current)

    def _make_shortcuts(self):
        QShortcut(QKeySequence("Ctrl+S"), self, activated=self.save_current)

    def open_wiki_dir(self):
        d = QFileDialog.getExistingDirectory(self, "Папка вики")
        if not d:
            return
        self.wiki_dir = d
        self.page_list.clear()
        for name in sorted(os.listdir(d)):
            if name.endswith((".wiki", ".txt", ".md")):
                self.page_list.addItem(name)
        self.status.showMessage(f"Вики: {d}, страниц: {self.page_list.count()}")

    def open_page(self, item):
        path = os.path.join(self.wiki_dir, item.text())
        with open(path, encoding="utf-8") as f:
            self.editor.setPlainText(f.read())
        self.current_file = path
        self.status.showMessage(f"Открыта: {path}")

    def save_current(self):
        if not self.current_file:
            return
        with open(self.current_file, "w", encoding="utf-8") as f:
            f.write(self.editor.toPlainText())
        self.status.showMessage(f"Сохранено: {self.current_file}")

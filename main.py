import sys
from urllib.parse import quote_plus

from PySide6.QtCore import QUrl
from PySide6.QtWidgets import QApplication, QMainWindow, QToolBar, QAction, QLineEdit
from PySide6.QtWebEngineWidgets import QWebEngineView


class Browser(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("StarterBrowser")
        self.resize(1100, 750)

        self.start_url = "https://duckduckgo.com"
        self.view = QWebEngineView()
        self.view.load(QUrl(self.start_url))
        self.setCentralWidget(self.view)

        toolbar = QToolBar("Navigation")
        toolbar.setMovable(False)
        self.addToolBar(toolbar)

        back_action = QAction("◀", self)
        back_action.setStatusTip("Back")
        back_action.triggered.connect(self.view.back)
        toolbar.addAction(back_action)

        forward_action = QAction("▶", self)
        forward_action.setStatusTip("Forward")
        forward_action.triggered.connect(self.view.forward)
        toolbar.addAction(forward_action)

        reload_action = QAction("⟳", self)
        reload_action.setStatusTip("Reload")
        reload_action.triggered.connect(self.view.reload)
        toolbar.addAction(reload_action)

        home_action = QAction("🏠", self)
        home_action.setStatusTip("Home")
        home_action.triggered.connect(self.load_home)
        toolbar.addAction(home_action)

        self.url_bar = QLineEdit()
        self.url_bar.setPlaceholderText("Enter a URL and press Enter…")
        self.url_bar.returnPressed.connect(self.load_url)
        toolbar.addWidget(self.url_bar)

        self.view.urlChanged.connect(self.update_url)
        self.url_bar.setText(self.start_url)

    def load_url(self):
        url_text = self.url_bar.text().strip()
        if not url_text:
            return

        if not url_text.startswith(("http://", "https://")):
            if "." not in url_text and "/" not in url_text:
                url_text = f"https://duckduckgo.com/?q={quote_plus(url_text)}"
            else:
                url_text = "https://" + url_text

        self.view.load(QUrl(url_text))

    def load_home(self):
        self.view.load(QUrl(self.start_url))

    def update_url(self, qurl):
        self.url_bar.setText(qurl.toString())


def main():
    app = QApplication(sys.argv)
    window = Browser()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

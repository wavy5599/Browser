from PyQt5.QtWidgets import QApplication, QMainWindow, QToolBar, QAction, QLineEdit
from PyQt5.QtWebEngineWidgets import QWebEngineView
import sys

class Browser(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("DavidBrowser")
        self.resize(1000, 700)

        # main web view
        self.view = QWebEngineView()
        self.view.load("https://www.google.com")
        self.setCentralWidget(self.view)

        # toolbar
        toolbar = QToolBar()
        self.addToolBar(toolbar)

        back_action = QAction("◀", self)
        back_action.triggered.connect(self.view.back)
        toolbar.addAction(back_action)

        forward_action = QAction("▶", self)
        forward_action.triggered.connect(self.view.forward)
        toolbar.addAction(forward_action)

        reload_action = QAction("⟳", self)
        reload_action.triggered.connect(self.view.reload)
        toolbar.addAction(reload_action)

        # url bar
        self.url_bar = QLineEdit()
        self.url_bar.returnPressed.connect(self.load_url)
        toolbar.addWidget(self.url_bar)

        # update url bar when page changes
        self.view.urlChanged.connect(self.update_url)

    def load_url(self):
        url = self.url_bar.text().strip()
        if url and not url.startswith("http"):
            url = "https://" + url
        self.view.load(url)

    def update_url(self, qurl):
        self.url_bar.setText(qurl.toString())

app = QApplication(sys.argv)
window = Browser()
window.show()
sys.exit(app.exec_())

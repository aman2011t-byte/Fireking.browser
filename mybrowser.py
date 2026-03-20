import sys
from PyQt6.QtCore import QUrl
from PyQt6.QtWidgets import QApplication, QMainWindow, QLineEdit, QToolBar, QPushButton
from PyQt6.QtWebEngineWidgets import QWebEngineView

class RealBrowser(QMainWindow):
    def __init__(self):
        super().__init__()
        # Browser Engine Setup
        self.browser = QWebEngineView()
        self.browser.setUrl(QUrl('https://www.google.com'))
        self.setCentralWidget(self.browser)
        self.showMaximized()

        # Navigation Bar
        navbar = QToolBar()
        self.addToolBar(navbar)

        # Back Button
        back_btn = navbar.addAction("Back")
        back_btn.triggered.connect(self.browser.back)

        # Reload Button
        reload_btn = navbar.addAction("Reload")
        reload_btn.triggered.connect(self.browser.reload)

        # URL Bar
        self.url_bar = QLineEdit()
        self.url_bar.setPlaceholderText("Enter URL and press Enter...")
        self.url_bar.returnPressed.connect(self.navigate_to_url)
        navbar.addWidget(self.url_bar)

        # Auto-update URL Bar
        self.browser.urlChanged.connect(self.update_url_bar)

    def navigate_to_url(self):
        url = self.url_bar.text()
        if not url.startswith('http'):
            url = 'http://' + url
        self.browser.setUrl(QUrl(url))

    def update_url_bar(self, q):
        self.url_bar.setText(q.toString())

# App Start
app = QApplication(sys.argv)
QApplication.setApplicationName('Aman Ka Browser')
window = RealBrowser()
app.exec()

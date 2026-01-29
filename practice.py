from playwright.sync_api import sync_playwright


class Alert:
    def __init__(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=False)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()

    def alert(self):
        self.page.goto('https://the-internet.herokuapp.com/javascript_alerts')
        self.page.wait_for_load_state('networkidle')
        self.page.on('dialog', lambda dialog:dialog.accept())
        self.page.locator("//button[normalize-space(text())='Click for JS Confirm']").click()
        result = self.page.locator("//p[normalize-space(text())='You clicked: Ok']").inner_text()
        print(result)
    
    def close(self):
        self.page.close()
        self.playwright.stop()

ALERT = Alert()
ALERT.alert()
ALERT.close()
        
class HomePage:

    def __init__(self, page):
        self.page = page
        self.get_started_link = page.get_by_role("link", name="Get started")
        self.star_link = page.get_by_role("link", name="Star microsoft/playwright on")
        self.docs_link = page.get_by_role("link", name="Docs")

    def open_homepage(self):
        self.page.goto("https://playwright.dev/")

    def click_get_started(self):
        self.get_started_link.click()

    def click_star_link(self):
        self.star_link.click()

    def click_docs(self):
        self.docs_link.click()

        
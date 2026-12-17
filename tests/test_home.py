from pages.installation_page import InstallationPage
import pytest
import re

from playwright.sync_api import Page, expect
from pages.home_page import HomePage

def test_homepage(home, page):
    home.open_homepage()
    expect(page).to_have_url("https://playwright.dev/")

def test_homepage_title(home, page):
    home.open_homepage()

    expect(page).to_have_title(re.compile("Playwright", re.IGNORECASE))

def test_click_get_started_link(home, page):
    home.open_homepage()
    home.click_get_started()

    installation = InstallationPage(page)
    expect(installation.heading).to_be_visible()

   
    print(page.url)

def test_get_started_link_visible(home):
    home.open_homepage()

    expect(home.get_started_link).to_be_visible()    


def test_star_link_visible(home):
    home.open_homepage()

    expect(home.star_link).to_be_visible()   


#def test_star_link_click(home):
 #   home.open_homepage()
 #   home.click_star_link()   

#def test_star_link_google(home, page):
   # home.open_homepage()

    #with page.expect_popup() as popup_info:
    #    home.click_star_link()

    #github_page = popup_info.value

    #expect(github_page).to_have_url(
    #    re.compile(r"github\.com/google/playwright")
    #) 

def test_star_link_click(home, page):
    home.open_homepage()

    with page.expect_popup() as popup_info:
        home.click_star_link()

    github_page = popup_info.value

    expect(github_page).to_have_url(
        re.compile(r"github\.com/microsoft/playwright")
    )   

def test_star_link_address(home):
    home.open_homepage()

   # expect(home.star_link).to_have_attribute(
    #    "href", re.compile(r"github\.com/google/playwright")
    #)   

    expect(home.star_link).to_have_attribute(
    "href", re.compile(r"github\.com/microsoft/playwright")
    )  

def test_get_started_link_text(home):
    home.open_homepage()

    expect(home.get_started_link).to_have_text("Get started")

def test_get_started_link_count(home):
    home.open_homepage()

    expect(home.get_started_link).to_have_count(1)    

def test_click_docs(home, page):
    home.open_homepage()
    home.click_docs()

    expect(page).to_have_url(
        re.compile(r"https://playwright\.dev/docs/")
    )    

def test_click_docs(home, page):
    home.open_homepage()
    home.click_docs()

    expect(page).to_have_url(
        re.compile(r"https://playwright\.dev/docs/")
    )
    page.go_back()

    expect(page).to_have_url("https://playwright.dev/")    

def test_forward_to_docs(home, page):
    home.open_homepage()
    home.click_docs()

    expect(page).to_have_url(
        re.compile(r"https://playwright\.dev/docs/")
    )

    page.go_back()
    expect(page).to_have_url("https://playwright.dev/")

    page.go_forward()
    expect(page).to_have_url(
        re.compile(r"https://playwright\.dev/docs/")
    )

@pytest.mark.parametrize("link_name", ["Get started", "Docs", "Search"])
def test_navigation_links_visible(home, link_name):
    home.open_homepage()

    links = {
    "Get started": home.get_started_link,
    "Docs": home.docs_link,
    "Star": home.star_link
}

    expect(links[link_name]).to_be_visible()    
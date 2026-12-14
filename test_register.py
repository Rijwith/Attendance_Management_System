from pathlib import Path
from playwright.sync_api import sync_playwright
import os

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.getenv('CHROME_BIN'))
    for width in (375, 1366):
        page = browser.new_page(viewport={'width':width,'height':820})
        page.set_default_timeout(3000)
        page.goto((Path(__file__).parent/'site/index.html').resolve().as_uri())
        page.click('#sample')
        page.select_option('#roster select >> nth=0','Absent')
        page.click('#bulk')
        page.reload()
        assert page.locator('#roster select').first.input_value() == 'Absent'
        page.fill('#find','Leaf')
        assert page.locator('#roster select').count()==1
        page.fill('#find','')
        page.fill('#roll','demo1')
        page.fill('#alias','Duplicate')
        page.click('#add button >> nth=0')
        assert 'unique' in page.inner_text('#note')
        page.fill('#day','2025-01-01')
        page.click('#bulk')
        assert '50%' in page.inner_text('#roster')
        with page.expect_download() as dl:
            page.click('#csv')
        assert len(dl.value.path().read_text().splitlines())==7
        page.once('dialog',lambda dialog:dialog.accept())
        page.click('#roster button >> nth=1')
        assert page.locator('#roster select').count()==2
        page.fill('#group','Class B')
        page.press('#group','Tab')
        assert page.locator('#roster select').count()==0
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.close()
    browser.close()

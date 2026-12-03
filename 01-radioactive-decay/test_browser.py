from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1180,'height':900},accept_downloads=True)
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.set_content((root/'index.html').read_text())
    assert page.locator('#testSummary').inner_text().startswith('10/10'),page.locator('#testList').inner_text()
    page.locator('#reset').click()
    slider=page.locator('#slider')
    before=slider.input_value()
    page.locator('#play').click()
    page.wait_for_timeout(500)
    assert slider.input_value()!=before
    page.locator('#play').click()
    with page.expect_download() as info:
        page.locator('#csv').click()
    assert len(Path(info.value.path()).read_text().splitlines())>5
    page.set_viewport_size({'width':360,'height':800})
    assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
    assert not errors,errors
    print(root.name,page.locator('#testSummary').inner_text(),'; playback, export and mobile passed')
    browser.close()

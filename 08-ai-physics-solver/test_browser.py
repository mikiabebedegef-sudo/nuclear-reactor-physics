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
    summary=page.locator('#testSummary').inner_text()
    assert summary.startswith('5/5'), page.locator('#testList').inner_text()
    assert len(page.locator('#metrics .metric').all())==4
    page.locator('#visual').screenshot(path=str(root/'preview.png'))
    page.locator('#results').screenshot(path=str(root/'results.png'))
    slider=page.locator('#slider')
    slider.evaluate('(e)=>{e.value=e.min;e.dispatchEvent(new Event("input"))}')
    before=page.locator('#stepText').inner_text()
    page.locator('#play').click()
    page.wait_for_timeout(600)
    assert page.locator('#stepText').inner_text()!=before
    slider.evaluate('(e)=>{e.value=e.max;e.dispatchEvent(new Event("input"))}')
    with page.expect_download() as info:
        page.locator('#export').click()
    assert len(Path(info.value.path()).read_text().splitlines())>5
    first=page.locator('input[type=number]').first
    initial=first.input_value()
    first.fill('0')
    page.locator('#run').click()
    assert 'Last valid' in page.locator('#error').inner_text()
    first.fill(initial)
    page.locator('#run').click()
    assert page.locator('#error').inner_text()==''
    page.set_viewport_size({'width':360,'height':800})
    assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
    assert not errors,errors
    print(root.name,summary,'; playback, scrub, CSV, validation, mobile and no browser exceptions passed')
    browser.close()

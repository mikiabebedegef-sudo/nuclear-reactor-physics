"""Optional Playwright browser verification for Scattering Lab."""
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    page = browser.new_page(viewport={'width': 1180, 'height': 850}, accept_downloads=True)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.set_content((root/'index.html').read_text())
    assert page.locator('#testSummary').inner_text() == '11/11 verification checks passed'
    page.locator('#equal').click()
    assert page.locator('#energy').inner_text() == '50.0%'
    assert page.locator('#labAngle').inner_text() == '45.0°'
    page.locator('#reverse').click()
    assert page.locator('#labAngle').inner_text() == 'Undefined'
    assert page.locator('#recoil').inner_text() == '100.0%'
    page.locator('#mass').fill('0')
    assert 'Last valid' in page.locator('#error').inner_text()
    page.locator('#oblique').click()
    page.locator('#play').click()
    page.wait_for_timeout(350)
    assert float(page.locator('#timeline').input_value()) > 0
    page.locator('#play').click()
    page.locator('#timeline').evaluate('(e)=>{e.value=900;e.dispatchEvent(new Event("input"))}')
    assert page.locator('#stage').inner_text() == 'Separation'
    page.locator('#animation').screenshot(path=str(root/'animation.png'))
    page.locator('#results').screenshot(path=str(root/'curves.png'))
    with page.expect_download() as info:
        page.locator('#csv').click()
    data=Path(info.value.path()).read_text().splitlines()
    assert len(data)==182 and 'cm_angle_deg' in data[0]
    page.locator('#reset').click()
    assert page.locator('#timeline').input_value() == '0'
    page.set_viewport_size({'width': 360, 'height': 780})
    assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
    assert not errors, errors
    print('PASS: 11 mathematical checks; presets, validation, playback, scrub, reset, CSV, mobile layout and no browser exceptions.')
    browser.close()

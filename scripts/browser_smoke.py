"""Exercise real API over HTTP in CI, or via TestClient bridge locally."""
import json, os
from pathlib import Path
from playwright.sync_api import sync_playwright
output=Path(os.getenv('PG_SCREENSHOTS','screenshots')); output.mkdir(parents=True,exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or None,headless=True,args=['--no-sandbox']); page=b.new_page(viewport={'width':1440,'height':1000},accept_downloads=True,device_scale_factor=1); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 from fastapi.testclient import TestClient
 from api.main import app
 client=TestClient(app)
 from pathlib import Path
 def api_bridge(source,path,body):
  response=client.get(path) if body is None else client.post(path,json=body)
  return {'ok':response.is_success,'data':response.json()}
 page.expose_binding('apiBridge',api_bridge)
 html=Path('laboratory/index.html').read_text().replace('<link rel="stylesheet" href="/lab/style.css">','<style>'+Path('laboratory/style.css').read_text()+'</style>').replace('<script defer src="/lab/app.js"></script>','').replace('<link rel="stylesheet" href="/lab/v4.css">','<style>'+Path('laboratory/v4.css').read_text()+'</style>').replace('<script defer src="/lab/v4.js"></script>','')
 if os.getenv("PG_LIVE_URL"):
  page.goto(os.environ["PG_LIVE_URL"],wait_until="domcontentloaded")
 else:
  page.set_content(html)
  page.evaluate("() => { window.fetch=async (path,options={})=>{const r=await window.apiBridge(path,options.body?JSON.parse(options.body):null);return {ok:r.ok,json:async()=>r.data}}; }")
  page.add_script_tag(content=Path('laboratory/app.js').read_text())
  page.add_script_tag(content=Path('laboratory/v4.js').read_text())
 page.wait_for_function("document.querySelector('#health').textContent.includes('faol')");assert page.locator('#verdict').get_attribute('aria-live') == 'polite'; assert page.locator('#evidence').get_attribute('aria-live') is None;page.wait_for_timeout(300);page.screenshot(path=str(output / 'PrimeGuard_V3_initial.png'),full_page=True)
 page.locator('#run-check').click();page.get_by_role('heading',name='Aniq tub son').wait_for();assert page.locator('#algorithms .algo').count()==3;assert page.locator('#trace-panel, .trace-jump, .bound-explorer, .bounds, .range-labels').count()==0;page.wait_for_timeout(300);page.screenshot(path=str(output / 'PrimeGuard_V44_result.png'),full_page=True)
 page.locator('#rounds').fill('32');assert page.locator('#round-value').inner_text()=='32';assert page.locator('#stale-result').is_visible();page.locator('#rounds').fill('20');assert not page.locator('#stale-result').is_visible()
 with page.expect_download() as dl: page.locator('#json').click()
 assert json.load(open(dl.value.path()))['n']=='104729'
 for n,title in [('91','Aniq murakkab son'),('170141183460469231731687303715884105727','Ehtimoliy tub son')]:
  page.locator('#candidate').fill(n);page.locator('#run-check').click();page.get_by_role('heading',name=title).wait_for();assert n in page.locator('.number-result').inner_text()
 page.locator('#candidate').fill('1');page.locator('#run-check').click();assert page.locator('#check-error').is_visible()
 page.locator('.lesson summary').click();page.locator('#run-lesson').click();page.get_by_role('heading',name='561 = 3 × 11 × 17').wait_for();page.locator('#nav-compare').click();page.locator('#trials').fill('3');page.locator('#bench-k').fill('5');page.locator('#run-benchmark').click();page.wait_for_selector('.bench-insight');assert page.locator('.bench-insight').count()==3;assert not page.locator('#bench-table').is_visible();page.locator('#bench-details summary').click();assert page.locator('#bench-table').is_visible();assert page.locator('#bench-table tbody tr').count()==18;page.locator('#bench-details summary').click();page.locator('#bench-kind').select_option('Murakkab (semiprime)');assert page.locator('.bench-insight').count()==3;assert all(x.endswith('ms') for x in page.locator('.bench-insight-time').all_inner_texts());page.locator('#chart-kind').select_option('line');assert page.locator('.chart-svg').is_visible();page.locator('#chart-kind').select_option('bar');page.wait_for_timeout(300);page.screenshot(path=str(output / 'PrimeGuard_V45_benchmark.png'),full_page=True)
 with page.expect_download() as dl: page.locator('#csv').click()
 assert 'Median_Time_ms' in open(dl.value.path(),encoding='utf-8-sig').read()
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(output / 'PrimeGuard_V45_benchmark_mobile.png'),full_page=True);page.locator('#nav-check').click();page.locator('#candidate').fill('104729');page.locator('#run-check').click();page.get_by_role('heading',name='Aniq tub son').wait_for();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.wait_for_timeout(300);page.screenshot(path=str(output / 'PrimeGuard_V3_mobile.png'),full_page=True);assert not errors,errors
 print('PASS: real API, prime/composite/127-bit, invalid input, simplified interface and stale-result warning, JSON, Carmichael, benchmark 18 rows, chart modes, CSV, 390px no horizontal overflow, no JS errors.');b.close()

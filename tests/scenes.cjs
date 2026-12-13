const assert = require('node:assert/strict')
const { pathToFileURL } = require('node:url')
const { chromium } = require('playwright-core')

;(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROME_BIN })
  try {
    const page = await browser.newPage({ reducedMotion: 'reduce' })
    const errors = []
    page.on('pageerror', e => errors.push(e.message))
    page.on('requestfailed', r => errors.push(r.url()))
    page.on('request', r => { if (/^https?:/.test(r.url())) errors.push(r.url()) })
    const open = async path => {
      await page.goto(new URL('../' + path, pathToFileURL(__filename)).href)
    }
    async function trace(slide, background, steps) {
      await open('workshops/index.html#' + slide)
      await page.waitForFunction(id => window.location.hash === '#' + id &&
        document.querySelector('#count').textContent.startsWith('0' + id.split('/')[1]), slide)
      for (const [lights, inside, conflict, record] of steps) {
        const state = await page.locator('#art').evaluate(el => ({
          road: el.querySelector('image')?.getAttribute('href').split('/').pop(),
          lamps: [...el.querySelectorAll('[data-lamp]')].filter(node => node.textContent === 'GO')
            .map(node => node.dataset.lamp).sort().join(''),
          occupant: el.querySelector('[data-inside]')?.dataset.inside,
          record: el.querySelector('[data-record]')?.dataset.record,
          conflict: !!el.querySelector('[data-conflict]')
        }))
        assert.deepEqual(state, { road: background, lamps: lights, occupant: inside, record, conflict: !!conflict }, slide)
        await page.click('#step')
      }
      assert.match(await page.innerText('#frame'), /^1\//)
    }
    await trace('3/5', 'mixed.png', [['EW'], ['EW','East'], ['', 'East'], ['S','East',true]])
    await trace('3/3', 'mixed.png', [['','East'], ['','East'], [''], ['S']])
    await trace('3/4', 'two-way.png', [['EW'], [''], ['NS'], [''], ['L']])
    await trace('3/7', 'two-way.png', [['EW'], [''], ['NS'], [''], ['LW',undefined,true]])
    await trace('5/6', 'two-way.png', [['','2',false,'2'], ['','2',false,'0'], ['S','2',true,'0']])
    await trace('5/7', 'two-way.png', [
      ['','2',false,'2'], ['','2',false,'2'], ['',undefined,false,'2'],
      ['',undefined,false,'0'], ['S',undefined,false,'0']
    ])
    await open('workshops/index.html#6/1')
    await page.waitForSelector('#art [data-seat]')
    assert.match(await page.innerText('#caption'), /Ben/)
    for (const [slide, confirmations] of [['6/5',[0,0,1,2]], ['6/6',[0,1,1,0,1,1]]]) {
      await open('workshops/index.html#' + slide)
      await page.waitForSelector('#step:visible', {timeout:2000})
      for (const count of confirmations) {
        assert.equal(await page.locator('#art [data-confirmation]').count(), count)
        await page.click('#step')
      }
    }
    await open('labs/index.html')
    await page.selectOption('#rule','overlap')
    await page.click('#E')
    await page.click('#S')
    assert.equal(await page.locator('[data-conflict]').count(), 1)
    await page.click('#C')
    assert.equal(await page.locator('[data-conflict]').count(), 0)
    await open('labs/cinema.html')
    assert.match(await page.textContent('[data-seat]'), /B3\s+FREE/)
    await page.click('#demo')
    assert.match(await page.textContent('[data-seat]'), /B3\s+Ben/)
    await page.click('#reset')
    assert.match(await page.textContent('[data-seat]'), /B3\s+FREE/)
    assert.deepEqual(errors, [])
    console.log('Occupancy, clearance, turns, stale messages, crossing and cinema scenes passed offline.')
  } finally { await browser.close() }
})()

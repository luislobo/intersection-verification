const assert = require('node:assert/strict')
const { pathToFileURL } = require('node:url')
const { chromium } = require('playwright-core')
const url = new URL('../workshops/index.html', pathToFileURL(__filename)).href

;(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROME_BIN })
  try {
    const page = await browser.newPage()
    page.setDefaultTimeout(2500)
    const errors = []
    page.on('pageerror', err => errors.push(err.message))
    page.on('request', req => { if (/^https?:/.test(req.url())) errors.push(req.url()) })
    await page.goto(url)
    await page.waitForSelector('#art image', {timeout: 1200})
    const photo = await page.locator('#art image').getAttribute('href')
    assert.ok(await page.evaluate(async src => {
      const img = new Image()
      img.src = src
      await img.decode()
      return img.naturalWidth === 1536 && img.naturalHeight === 1024
    }, photo))
    const palette = () => page.evaluate(() => getComputedStyle(document.body).backgroundColor)
    const day = await palette()
    await page.click('#night')
    assert.notEqual(await palette(), day)
    const step = page.locator('#step')
    await step.hover()
    const colors = await step.evaluate(el => [getComputedStyle(el).color, getComputedStyle(el).backgroundColor])
    assert.notEqual(colors[0], colors[1])
    for (const lights of [['STOP', 'STOP'], ['GO', 'STOP'], ['GO', 'GO']]) {
      assert.deepEqual(await page.locator('#art [data-lamp]').allTextContents(), lights)
      await page.click('#step')
    }
    assert.deepEqual(await page.locator('#art [data-lamp]').allTextContents(), ['STOP','STOP'])
    await page.click('#night')
    assert.equal(await palette(), day)
    for (const [width, height] of [[1280, 720], [390, 844]]) {
      await page.setViewportSize({width, height})
      if (width === 390) await page.click('#night')
      await page.click('#menu')
      assert.equal(await page.locator('#sessions button').count(), 6)
      for (let session = 1; session <= 6; session++) {
        await page.locator('#sessions button').nth(session - 1).click()
        for (let i = 1; i <= 8; i++) {
          const key = session + '/' + i
          assert.equal(page.url().split('#')[1], key)
          assert.equal(await page.innerText('#time'), ['00–02','02–06','06–10','10–15','15–19','19–24','24–28','28–30'][i-1])
          assert.equal(await page.isVisible('#answer'), false)
          assert.equal(await page.isVisible('#reveal'), i > 4)
          assert.ok(await page.innerText('h1'))
          if (i > 4) {
            await page.click('#reveal')
            assert.ok(await page.isVisible('#answer'))
          }
          assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth &&
            (innerWidth < 800 || document.documentElement.scrollHeight <= innerHeight + 1)), key + ' overflow at ' + width)
          if (await page.isVisible('#step')) {
            const before = await page.innerText('#frame')
            await page.click('#step')
            assert.notEqual(await page.innerText('#frame'), before)
          }
          await page.click('#notes')
          assert.ok(await page.innerText('#cue'))
          await page.keyboard.press('Escape')
          await page.click('#next')
        }
      }
      await page.keyboard.press('Escape')
    }
    await page.reload()
    assert.equal(await page.isVisible('#answer'), false)
    await page.keyboard.press('r')
    assert.ok(await page.isVisible('#answer'))
    await page.keyboard.press('ArrowLeft')
    assert.equal(await page.isVisible('#answer'), false)
    await page.goto(url + '#999/99')
    await page.waitForURL(url + '#1/1')
    await page.clock.install()
    await page.reload()
    await page.click('#clock')
    await page.clock.fastForward(900000)
    assert.match(await page.innerText('#clock'), /15:00/)
    assert.ok(await page.locator('#clock.warn').count())
    await page.click('#clock')
    const paused = await page.innerText('#clock')
    await page.clock.fastForward(5000)
    assert.equal(await page.innerText('#clock'), paused)
    await page.click('#reset')
    assert.match(await page.innerText('#clock'), /30:00/)
    assert.deepEqual(errors, [])
    console.log('Six workshops, 48 slides, both widths, steps, notes, answer isolation and route recovery passed.')
  } finally { await browser.close() }
})()

const { chromium } = require('playwright-core')
const assert = require('node:assert/strict')
;(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROME_BIN, headless: true })
  try {
    for (const width of [390, 1170]) {
      const p = await browser.newPage({ viewport: { width, height: 940 } })
      const errors = []
      p.on('pageerror', (e) => errors.push(e.message))
      p.setDefaultTimeout(3000)
      await p.goto(new URL('../labs/index.html', require('node:url').pathToFileURL(__filename)).href)

      const click = (sel) => p.click(sel),
        change = (s, v) => p.selectOption(s, v)
      await click('#S')
      await click('#C')
      await click('#S')
      assert.match(await p.textContent('#diagram'), /South green/)
      await change('#rule', 'rotate')
      assert(await p.isDisabled('#E'))
      await click('#S')
      await click('#C')
      assert(await p.isDisabled('#S'))
      await click('#E')
      await change('#rule', 'overlap')
      await click('#E')
      await click('#S')
      assert.match(await p.textContent('#notice'), /Conflict/)
      await change('#rule', 'stuck')
      await click('#E')
      assert.match(await p.textContent('#notice'), /failed/)
      await click('#W')
      await click('#tactics button')
      for (let i = 0; i < 3; i++) await click('#tactics button:last-child')
      assert.match(await p.textContent('#goal'), /No goals remaining/)
      await change('#fault', 'broken')
      await click('#tactics button')
      await click('#tactics button:nth-child(2)')
      await click('#tactics button:last-child')
      assert.match(await p.textContent('#goal'), /⊢ False/)
      assert.equal(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true)
      assert.deepEqual(errors, [])
      console.log('Crossing and proof passed', width)
      await p.click('a[href="cinema.html"]')
      for (const rule of ['blind', 'atomic']) {
        await p.selectOption('#mode', rule)
        await p.click('#demo')
        assert.equal(await p.textContent('#receipts'), rule === 'atomic' ? 'Ana' : 'Ana + Ben')
        assert.equal(await p.textContent('#owner'), rule === 'atomic' ? 'Owner · Ana' : 'Owner · Ben')
        assert.equal(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true)
        let races = 0
        for (const seq of ['aabb', 'abab', 'abba', 'baab', 'baba', 'bbaa']) {
          await p.click('#reset')
          for (const k of seq) if (await p.isEnabled('#' + k)) await p.click('#' + k)
          assert.equal((await p.isDisabled('#a')) && (await p.isDisabled('#b')), true)
          if (await p.locator('#monitor.bad').count()) races++
        }
        assert.equal(races, rule === 'atomic' ? 0 : 4)
        console.log(width, rule, races, 'conflicts')
      }
      assert.deepEqual(errors, [])
      await p.close()
    }
  } finally {
    await browser.close()
  }
})().catch((e) => {
  console.error(e)
  process.exitCode = 1
})

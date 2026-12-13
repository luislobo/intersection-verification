// Capture the same workshop frames for the reading material, including the PDF.
const { chromium } = require('playwright-core')
const { mkdir } = require('node:fs/promises')
const { resolve } = require('node:path')
const { pathToFileURL } = require('node:url')
const root = resolve(__dirname, '..')
const frames = [
  ['start', '1/1', 1], ['east', '1/1', 2], ['overlap', '1/1', 3],
  ['clearance', '3/1', 3], ['turn', '3/4', 5], ['stale', '5/6', 2],
  ['south', '4/1', 2], ['handoff', '5/1', 3], ['cinema', '6/1', 1], ['ticket', '6/5', 3]
]

;(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROME_BIN })
  try {
    const dir = resolve(root, 'diagrams/scenes')
    await mkdir(dir, { recursive: true })
    const page = await browser.newPage({viewport:{width:1440,height:900},reducedMotion:'reduce'})
    await page.goto(pathToFileURL(resolve(root, 'workshops/index.html')).href)
    await page.addStyleTag({content:'#art svg {width:960px;max-height:none} figure {width:960px;border-radius:0}'})
    for (const [name,slide,frame] of frames) {
      await page.evaluate(([pos,stepNumber]) => {
        const [workshop, slide] = pos.split('/').map(Number)
        go(workshop-1,slide-1)
        for (let i=1;i<stepNumber;i++) step()
      }, [slide,frame])
      await page.evaluate(() => Promise.all([...document.querySelectorAll('#art image')].map(node => {
        const img = new Image()
        img.src = node.href.baseVal
        return img.decode()
      })))
      await page.locator('#art svg').screenshot({ path:resolve(dir,name+'.jpg'),quality:92 })
    }
  } finally { await browser.close() }
})()

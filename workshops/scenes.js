// All pages use the same local images. Coordinates refer to the 1536 × 1024 aerial views.
const trainingScenes = (() => {
  const folder = new URL('.', document.currentScript.src)
  const asset = file => new URL(file, folder).href
  const directions = { E:'East', S:'South', W:'West', N:'North', L:'Left turn' }
  const labels = { E:'E →', S:'S ↓', W:'W ←', N:'N ↑', L:'Left' }

  // Signal positions and label offsets stay clear of the road markings.
  const heads = {
    E:[446,705,-214,0], S:[565,111,-214,0], W:[1090,310,214,0],
    N:[965,915,214,0], L:[446,913,-214,0]
  }
  const layouts = {
    one: {
      photo:'one-way.png',
      heads:{ E:[446,608,-214,110], S:[611,105,-214,0] },
      paths:{ E:'M407 507H1198', S:'M742 279V790' }
    },
    mixed: {
      photo:'mixed.png',
      paths:{ E:'M483 562H1460', W:'M1040 444H76', S:'M768 262V944' }
    },
    full: {
      photo:'two-way.png',
      paths:{ E:'M469 562H1460', W:'M1056 444H76', S:'M708 254V944', N:'M826 753V80',
              L:'M469 562H670 Q826 562 826 406V80' }
    },
    replay: {
      photo:'two-way.png',
      paths:{ E:'M469 562H1460', S:'M708 254V944' }
    }
  }

  function signal(key,green,[x,y,dx,dy]) {
    return `<g transform="translate(${x} ${y})">
      <rect x="-37" y="-87" width="74" height="174" rx="16" fill="#080f1b" stroke="#e6edf7" stroke-width="4"/>
      <circle cy="-54" r="22" fill="${green?'#391b25':'#ff404c'}"/>
      <circle r="20" fill="#352a16"/>
      <circle cy="54" r="22" fill="${green?'#21f598':'#0b3124'}"/>
      <g transform="translate(${dx} ${dy})" fill="white" font-size="42" font-weight="bold">
        <rect x="-162" y="-43" width="324" height="86" rx="15" fill="#0b172c" stroke="#fff" stroke-width="3"/>
        <text x="-137" y="14">${labels[key]}</text>
        <text data-lamp="${key}" x="134" y="14" text-anchor="end" fill="${green?'#64ffb7':'#ff9ca5'}">${green?'GO':'STOP'}</text>
      </g>
    </g>`
  }

  function route(path, key, layout) {
    const ends = {
      E:[1460,562,0], W:[76,444,180], S:[layout==='mixed'?768:708,944,90],
      N:[826,80,-90], L:[826,80,-90]
    }
    const [x,y,turn] = ends[key]
    return `<path d="${path}" stroke="#071e2b" stroke-width="24"/>
      <path d="${path}" stroke="#3bffa7" stroke-width="16" stroke-dasharray="30 16"/>
      ${layout==='one'?'':`<path transform="translate(${x} ${y}) rotate(${turn})"
        d="M24 0L-36 -35V35Z" fill="#3bffa7" stroke="#071e2b" stroke-width="6"/>`}`
  }

  function conflict(x,y) {
    return `<g data-conflict="" transform="translate(${x} ${y})">
      <circle r="70" fill="#ac1127" stroke="white" stroke-width="7"/>
      <path d="M-33 -33L33 33M33 -33L-33 33" stroke="white" stroke-width="16"/>
    </g>`
  }

  function vehicle(inside) {
    const x = inside ? 765 : 354
    return `<g transform="translate(${x} 562)" ${inside?`data-inside="${inside}"`:''}>
      <rect x="-88" y="-38" width="171" height="85" rx="29" opacity=".55"/>
      <image x="-93" y="-46" width="186" height="93" href="${asset('car.png')}"/>
      ${typeof inside === 'number' ? `<circle r="33" fill="#0b172c" stroke="white" stroke-width="3"/>
        <text fill="white" text-anchor="middle" y="17" font-size="48" font-weight="bold">${inside}</text>` : ''}
    </g>`
  }

  function scene(photo,description,overlay) {
    return `<svg viewBox="0 0 1536 1024" role="img" aria-label="${description}" font-family="Consolas, monospace">
      <title>${description}</title>
      <image width="1536" height="1024" href="${asset(photo)}"/>
      ${overlay}
    </svg>`
  }

  function crossing(layout,green,{inside,waiting,record}={}) {
    const plan = layouts[layout]
    const keys = Object.keys(plan.paths)
    const on = key => green.includes(key)
    const notes = keys.map(k => directions[k]+(on(k)?' green':' red'))
    const paths = keys.filter(on).map(k => route(plan.paths[k],k,layout)).join('')
    const lamps = keys.map(k => signal(k,on(k),(plan.heads || heads)[k])).join('')
    let warning = ''
    if (on('E') && on('S')) warning = conflict(742,507)
    if (on('W') && on('L')) warning = conflict(821,444)
    // Keep the vehicle and ID visible when the conflicting path opens.
    if (inside && on('S')) warning = conflict(layout==='mixed'?768:708,432)
    if (waiting) notes.push('East waiting')
    if (inside) notes.push(inside==='East'?'East inside':`Car ${inside} inside`)
    if (warning) notes.push('Conflict')
    let status = ''
    if (record !== undefined) {
      notes.push(`Recorded ${record}, physical ${inside || 0}`)
      status = `<g data-record="${record}" fill="white" font-size="43" font-weight="bold">
        <rect x="916" y="51" width="562" height="177" rx="20" fill="#0b172c" stroke="white" stroke-width="3"/>
        <text x="966" y="122">Record    · ${record || 'empty'}</text>
        <text x="966" y="189">Inside    · ${inside || 'empty'}</text>
      </g>`
    }
    return scene(plan.photo,notes.join(', '),`<g fill="none">${paths}</g>
      ${lamps}${waiting||inside?vehicle(inside):''}${status}${warning}`)
  }

  function cinema(owner,receipts) {
    const status = owner || 'FREE'
    const tickets = receipts.map((buyer,i)=>`<g data-confirmation="${buyer}" transform="translate(${i?807:73} 751)">
      <rect width="656" height="194" rx="17" fill="#f6f9ff" stroke="#0b172c" stroke-width="6"/>
      <path d="M470 0V194" stroke="#415478" stroke-width="4" stroke-dasharray="10 9"/>
      <text x="43" y="65" font-size="41">CONFIRMED</text>
      <text x="41" y="150" font-size="86">${buyer}</text>
      <text x="515" y="126" font-size="77">B3</text>
    </g>`).join('')
    return scene('cinema.png',`B3 · ${status}. Confirmations · ${receipts.join(' and ') || 'none'}`,
      `<g fill="#0b172c" font-weight="bold">
        <g data-seat="B3" text-anchor="middle" fill="white">
          <rect x="641" y="342" width="254" height="321" rx="55" fill="#0b172c" fill-opacity=".82" stroke="${owner?'#ffc859':'#46ffae'}" stroke-width="15"/>
          <text x="768" y="496" font-size="110">B3</text>
          <text x="768" y="586" font-size="66" fill="${owner?'#ffc859':'#46ffae'}">${status}</text>
        </g>${tickets}
      </g>`)
  }

  return {crossing,cinema}
})()

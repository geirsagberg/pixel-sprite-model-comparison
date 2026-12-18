import { readFileSync } from 'node:fs'
import { execFileSync } from 'node:child_process'

const palette = {
  '.': '00000000', '#': '1c182b', n: '39324e', v: '605b7b',
  b: '763535', c: 'bd6035', t: 'ee994a', y: 'ffdb65',
  s: 'ffca88', w: 'fff3c4',
  d: '104956', g: '0d807c', a: '2db894', h: '92e6ac',
  r: 'a32443', R: 'ed4141', o: 'ff8350',
}

const frames = readFileSync('pixels.txt', 'utf8').trim().split(/\r?\n\r?\n/)
const rgba = []
for (const frame of frames) {
  const rows = frame.split(/\r?\n/)
  if (rows.length !== 32 || rows.some(row => row.length !== 32)) {
    throw new Error('Each frame must be 32 by 32')
  }
  for (const symbol of rows.join('')) {
    const color = palette[symbol]
    if (!color) throw new Error('Unknown pixel ' + symbol)
    rgba.push(Buffer.from(color.length === 6 ? color + 'ff' : color, 'hex'))
  }
}

const input = Buffer.concat(rgba)
function render(...args) {
  execFileSync('magick', ['-size', '32x32', '-depth', '8', 'rgba:-', ...args], { input })
}

render('+append', '+repage', 'sheet.png')
render('-sample', '800%', '-set', 'delay', '10', '-set', 'dispose', 'background', '-loop', '0', 'walk.gif')

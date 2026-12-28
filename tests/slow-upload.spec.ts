// P524: the long upload used by /api/telegram/post. Local server only, no Telegram.
import { test, expect } from '@playwright/test'
import http from 'http'
import type { AddressInfo } from 'net'
import { sendForm, neverSent } from '../lib/slow-upload'

async function withServer(handler: http.RequestListener, run: (url: string) => Promise<void>) {
  const server = http.createServer(handler)
  await new Promise<void>((r) => server.listen(0, '127.0.0.1', r))
  try { await run(`http://127.0.0.1:${(server.address() as AddressInfo).port}/`) }
  finally { server.closeAllConnections(); server.close() }
}

function form() {
  const f = new FormData()
  f.append('caption', 'Ҳадис ﷺ')
  f.append('video', new Blob([new Uint8Array(1000)], { type: 'video/mp4' }), 'r.mp4')
  return f
}

test('the form arrives whole and the answer comes back', async () => {
  await withServer((req, res) => {
    const chunks: Buffer[] = []
    req.on('data', (c) => chunks.push(c))
    req.on('end', () => {
      const s = Buffer.concat(chunks).toString('utf8')
      const ok = /^multipart\/form-data; boundary=/.test(req.headers['content-type'] || '') &&
        s.includes('Ҳадис ﷺ') && s.includes('filename="r.mp4"')
      res.end(JSON.stringify({ ok, result: { message_id: 7 } }))
    })
  }, async (url) => {
    expect(await sendForm(url, form())).toEqual({ status: 200, data: { ok: true, result: { message_id: 7 } } })
  })
})

test('no answer in time is an error that does not claim nothing was sent', async () => {
  await withServer(() => {}, async (url) => {
    const e = await sendForm(url, form(), 300).catch((x) => x)
    expect(e).toBeInstanceOf(Error)
    expect(neverSent(e)).toBe(false)
  })
})

test('a refused connection is known to have sent nothing', async () => {
  let dead = ''
  await withServer(() => {}, async (url) => { dead = url })
  const e = await sendForm(dead, form()).catch((x) => x)
  expect(neverSent(e)).toBe(true)
})

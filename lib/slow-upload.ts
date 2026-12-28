// lib/slow-upload.ts
// P524: POST a form that may take many minutes on a slow uplink.
//
// fetch cannot do this: Node's implementation gives up 300 s after the request when no response
// headers have arrived, even while the body is still uploading. node:http(s) has no such limit, so
// the only one here is ours.

import http from 'http'
import https from 'https'

export const SEND_LIMIT_MS = 30 * 60_000

// the connection was never made, so the other side has nothing
const NOT_SENT = ['ENOTFOUND', 'EAI_AGAIN', 'ECONNREFUSED', 'ENETUNREACH', 'EHOSTUNREACH']
export const neverSent = (e: any) => NOT_SENT.includes(e?.code)

export async function sendForm(url: string, form: FormData, limitMs = SEND_LIMIT_MS):
  Promise<{ status: number; data: any }> {
  const encoded = new Response(form)
  const type = encoded.headers.get('content-type') || ''
  const body = Buffer.from(await encoded.arrayBuffer())
  const client = url.startsWith('http:') ? http : https
  return new Promise((resolve, reject) => {
    const req = client.request(url, {
      method: 'POST',
      headers: { 'Content-Type': type, 'Content-Length': body.length },
      signal: AbortSignal.timeout(limitMs),
    }, (res) => {
      const chunks: Buffer[] = []
      res.on('data', (c) => chunks.push(c))
      res.on('error', reject)
      res.on('end', () => {
        try {
          resolve({ status: res.statusCode || 0, data: JSON.parse(Buffer.concat(chunks).toString('utf8')) })
        } catch (e) { reject(e) }
      })
    })
    req.on('error', reject)
    req.end(body)
  })
}

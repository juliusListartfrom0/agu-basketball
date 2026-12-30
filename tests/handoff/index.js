'use strict'
const { makeService } = require('./handler')

function build({ env, readers, publishers, verify, db }) {
  const handle = makeService(db, env)
  return async (event) => {
    const reply = (statusCode, body) => ({
      statusCode,
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    })
    try {
      const authorization = event.headers?.authorization || event.headers?.Authorization
      if (!env || event.httpMethod !== 'POST' || !/^Bearer \S+$/.test(authorization || ''))
        return reply(403, { ok: false })
      const uid = await verify(authorization)
      if (!uid || !(readers.has(uid) || publishers.has(uid))) return reply(403, { ok: false })
      const data = JSON.parse(event.body)
      const result = await handle(data, uid, publishers.has(uid))
      return reply(200, { ok: true, environment: env, result })
    } catch {
      return reply(409, { ok: false, error: 'Check target, coverage, version and request receipt.' })
    }
  }
}

exports.build = build

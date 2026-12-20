// Run the packaged plugin with synthetic events and verify the native window's lifetime.
import { resolve } from 'node:path'
import { pathToFileURL } from 'node:url'
import { spawn } from 'node:child_process'
import { once } from 'node:events'
import assert from 'node:assert/strict'

if (process.argv[2]) {
  const child = spawn(process.execPath, [import.meta.filename], {
    cwd:resolve(process.argv[2]), stdio:['pipe','inherit','pipe'], timeout:90000
  })
  let output = ''
  child.stderr.on('data', chunk => {
    output += chunk
    process.stderr.write(chunk)
    if (output.includes('Desktop pet ready') && !child.stdin.writableEnded) child.stdin.end('ready')
  })
  const [code] = await once(child,'exit')
  assert.equal(code,0)
  assert.match(output,/Desktop pet ready/)
} else {
  const { apply } = await import(pathToFileURL(resolve('index.js')))
  const handlers = {}
  let cleanup
  apply({on(key, fn) { handlers[key] = fn }, effect(fn) { cleanup = fn() }})
  await once(process.stdin,'data')
  handlers['agent/status']({agent:{session:{id:'test'}},status:'running'})
  handlers['session/event']({id:'test'}, {type:'tool/call',data:{name:'read',callId:'1'}})
  setTimeout(cleanup,1300)
}

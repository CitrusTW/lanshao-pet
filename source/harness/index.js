import { windowsPet } from './windows.js'
import { spawn } from 'node:child_process'
import { fileURLToPath } from 'node:url'

export const name = 'lanshao'
const here = path => fileURLToPath(new URL(path, import.meta.url))

// The companion receives row numbers only, never messages or tool arguments.
export function connect(ctx, show) {
  const busy = new Set(), tools = new Map()
  let previous
  function render() {
    const next = [...tools.values()].some(calls => [...calls.values()].includes(6))
      ? 6 : tools.size ? 8 : busy.size ? 7 : 0
    if (next !== previous) show(next)
    previous = next
  }
  function finish(id) {
    busy.delete(id)
    tools.delete(id)
    render()
  }
  ctx.on('agent/status', ({agent, status}) => {
    const id = agent.session.id
    if (status === 'idle') return finish(id)
    busy.add(id)
    render()
  })
  ctx.on('agent/disposed', ({agent}) => finish(agent.session.id))
  ctx.on('agent/error', () => show(5))
  ctx.on('session/event', (session, event) => {
    const id = session.id
    if (event.type === 'turn/end') {
      finish(id)
      if (event.data.reason.kind === 'error') show(5)
      return
    }
    if (event.type === 'turn/start') busy.add(id)
    else if (event.type === 'tool/call') {
      if (!tools.has(id)) tools.set(id, new Map())
      const waiting = /ask_user|request_user_input|ask_question|ask_user_question/i.test(event.data.name)
      tools.get(id).set(event.data.callId, waiting ? 6 : 8)
    } else if (event.type === 'tool/result') {
      const calls = tools.get(id)
      calls?.delete(event.data.message.toolCallId)
      if (!calls?.size) tools.delete(id)
    } else return
    render()
  })
}

export function apply(ctx) {
  if (!['darwin','win32'].includes(process.platform)) return
  const sheet = here('spritesheet.png')
  let proc
  try {
    proc = process.platform === 'win32' ? windowsPet() : spawn('/usr/bin/swift', [here('Pet.swift'),sheet], {stdio:['pipe','ignore','inherit']})
  } catch (error) {
    console.warn('[Lanshao] Could not start desktop pet:', error.message)
    return
  }
  proc.on('error', err => console.warn('[Lanshao]',err.message))
  proc.stdin.on('error', () => {})
  connect(ctx, row => { if (proc.stdin.writable) proc.stdin.write(row+'\n') })
  ctx.effect(() => () => { proc.stdin.end() })
}

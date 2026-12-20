import assert from 'node:assert/strict'
import { connect } from './index.js'
const handlers = {}, states = []
connect({on: (key, fn) => { handlers[key] = fn }}, row => states.push(row))
const status = (id, status) => handlers['agent/status']({agent:{session:{id}}, status})
const event = (type,data) => handlers['session/event']({id:'a'}, {type,data})
status('a','running')
event('turn/start')
event('tool/call',{name:'read',callId:'1'})
event('tool/call',{name:'ask_user',callId:'2'})
event('tool/result',{message:{toolCallId:'2'}})
event('tool/result',{message:{toolCallId:'1'}})
status('b','running')
event('turn/end',{reason:{kind:'done'}})
status('b','idle')
status('a','running')
event('turn/end',{reason:{kind:'error'}})
assert.deepEqual(states,[7,8,6,8,7,0,7,0,5])
console.log('PASS', states)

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

// A question in one session takes priority over another session's tools.
states.length = 0
status('a','running')
event('tool/call',{name:'read',callId:'3'})
const question = {id:'b'}
handlers['session/event'](question,{type:'tool/call',data:{name:'request_user_input',callId:'4'}})
handlers['agent/disposed']({agent:{session:question}})
event('tool/result',{message:{toolCallId:'3'}})
status('a','idle')
assert.deepEqual(states,[7,8,6,8,7,0])
console.log('PASS cross-session priority', states)

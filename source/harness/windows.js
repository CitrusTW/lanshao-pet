import { spawn, execFileSync } from 'node:child_process'
import { mkdtempSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

export function windowsPet(mode) {
  const net = join(process.env.SystemRoot, 'Microsoft.NET', 'Framework64', 'v4.0.30319')
  const folder = mkdtempSync(join(tmpdir(), 'lanshao-'))
  const exe = join(folder, 'Companion.exe')
  const clean = () => rmSync(folder, {recursive:true, force:true, maxRetries:3})
  try {
    const refs = ['WindowsBase', 'PresentationCore', 'PresentationFramework']
      .map(lib => '/reference:' + join(net, 'WPF', lib + '.dll'))
    execFileSync(join(net, 'csc.exe'), [
      '/nologo', '/codepage:65001', '/out:' + exe, ...refs,
      '/reference:' + join(net,'System.Xaml.dll'), fileURLToPath(new URL('Pet.cs', import.meta.url))
    ], {stdio:'inherit', windowsHide:true})
    const sheet = fileURLToPath(new URL('spritesheet.png', import.meta.url))
    const child = spawn(exe, mode ? [sheet, mode] : [sheet], {
      windowsHide:true, stdio:[mode ? 'ignore' : 'pipe', 'inherit', 'inherit']
    })
    child.once('close', clean)
    return child
  } catch (error) {
    clean()
    throw error
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const mode = process.argv[2]
  if (!['--preview', '--check'].includes(mode)) throw new Error('Expected --preview or --check')
  windowsPet(mode).on('exit', code => { process.exitCode = code ?? 1 })
}

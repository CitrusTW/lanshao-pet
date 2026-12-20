import AppKit

let args = CommandLine.arguments
guard args.count > 1, let atlas = NSImage(contentsOfFile: args[1])?.cgImage(forProposedRect:nil,context:nil,hints:nil),
      atlas.width == 1536, atlas.height == 1872 else { fatalError("Expected 1536 × 1872 spritesheet.png") }
let names = ["待机","右跑","左跑","挥手","写轮眼","出错","等待","工作","审阅"]
let delay = [0.36,0.105,0.105,0.21,0.12,0.155,0.2,0.16,0.15]
let frames = [6,8,8,4,5,8,6,6,6].enumerated().map { row, count in
    (0..<count).map { col in
        NSImage(cgImage:atlas.cropping(to:CGRect(x:col*192,y:row*208,width:192,height:208))!,
                size:NSSize(width:192,height:208))
    }
}
// Flash once per review, then keep the regular bubble loop for long tools.
func animationFrame(row: Int, step: Int) -> (image: NSImage, duration: TimeInterval) {
    if row == 8 && step == 5 { return (frames[4][2], 0.28) }
    return (frames[row][step % frames[row].count], delay[row])
}
final class Companion: NSImageView {
    var base = 0, current = -1, index = 0
    var timer: Timer?, restore: Timer?
    var start = NSPoint.zero, origin = NSPoint.zero
    var dragging = false, greeting = false
    override func acceptsFirstMouse(for event: NSEvent?) -> Bool { true }
    func displayRow(_ row:Int) {
        if current == row { return }
        current = row
        index = 0
        timer?.invalidate()
        tick()
    }
    func tick() {
        let frame = animationFrame(row:current,step:index)
        image = frame.image
        index += 1
        let clock = Timer(timeInterval:frame.duration,repeats:false) { [weak self] _ in
            MainActor.assumeIsolated { self?.tick() }
        }
        timer = clock
        RunLoop.main.add(clock,forMode:.common)
    }
    func receive(_ row:Int) {
        if row == 5 { play(5); return }
        base = row
        if greeting && row != 0 {
            restore?.invalidate()
            restore = nil
            greeting = false
        }
        if !dragging && restore == nil { displayRow(row) }
    }
    func play(_ row:Int, startup:Bool = false) {
        greeting = startup
        current = -1  // Explicit previews restart even when the row is unchanged.
        restore?.invalidate()
        displayRow(row)
        restore = Timer.scheduledTimer(withTimeInterval:2.4,repeats:false) { [weak self] _ in
            MainActor.assumeIsolated {
                guard let self else { return }
                self.restore = nil
                self.greeting = false
                if !self.dragging { self.displayRow(self.base) }
            }
        }
    }
    override func mouseDown(with event:NSEvent) {
        start = NSEvent.mouseLocation
        origin = window!.frame.origin
    }
    override func mouseDragged(with event:NSEvent) {
        let p = NSEvent.mouseLocation
        let dx = p.x-start.x, dy = p.y-start.y
        if !dragging && hypot(dx,dy)<4 { return }
        dragging = true
        greeting = false
        restore?.invalidate()
        restore = nil
        displayRow(event.deltaX < 0 ? 2 : 1)
        guard let bounds = NSScreen.screens.first(where: { $0.frame.contains(p) })?.visibleFrame else { return }
        window?.setFrameOrigin(NSPoint(x:max(bounds.minX,min(origin.x+dx,bounds.maxX-frame.width)),
                                       y:max(bounds.minY,min(origin.y+dy,bounds.maxY-frame.height))))
    }
    override func mouseUp(with event:NSEvent) {
        if dragging { dragging = false; displayRow(base) } else { play(3) }
    }
    @objc func preview(_ sender:NSMenuItem) { play(sender.tag) }
    override func rightMouseDown(with event:NSEvent) {
        let options = NSMenu()
        for (i,title) in names.enumerated() {
            let item = options.addItem(withTitle:title,action:#selector(preview(_:)),keyEquivalent:"")
            item.tag = i
            item.target = self
        }
        options.addItem(.separator())
        let quit = options.addItem(withTitle:"退出岚少 · Quit pet",action:#selector(NSApplication.terminate(_:)),keyEquivalent:"")
        quit.target = NSApp
        NSMenu.popUpContextMenu(options,with:event,for:self)
    }
}

if args.contains("--check") {
    precondition(frames.map { $0.count }.reduce(0,+) == 57)
    for step in 0..<18 {
        let frame = animationFrame(row:8, step:step)
        precondition(frame.image === (step == 5 ? frames[4][2] : frames[8][step % 6]))
        precondition(frame.duration == (step == 5 ? 0.28 : 0.15))
    }
    let probe = Companion(frame:.zero)
    for row in [7, 8, 6] {
        probe.play(3, startup:true)
        probe.receive(0)
        precondition(probe.current == 3)
        probe.receive(row)
        precondition(probe.current == row && probe.restore == nil)
        probe.receive(0)
        precondition(probe.current == 0)
    }
    probe.play(8)
    probe.receive(7)
    precondition(probe.current == 8 && probe.base == 7)
    probe.tick()
    probe.play(8)
    precondition(probe.index == 1)
    print("57 frames, one Sharingan flash per review")
    exit(0)
}

let app = NSApplication.shared
app.setActivationPolicy(.accessory)
guard let screen = NSScreen.main?.visibleFrame else {
    FileHandle.standardError.write(Data("[Lanshao] No screen available. Start from a graphical desktop session.\n".utf8))
    exit(1)
}
let rect = NSRect(x:screen.maxX-168,y:screen.minY+64,width:144,height:156)
let panel = NSPanel(contentRect:rect,styleMask:[.borderless,.nonactivatingPanel],backing:.buffered,defer:false)
panel.isOpaque = false
panel.backgroundColor = .clear
panel.hasShadow = false
panel.hidesOnDeactivate = false
panel.level = .floating
panel.collectionBehavior = [.canJoinAllSpaces,.fullScreenAuxiliary]
let pet = Companion(frame:NSRect(origin:.zero,size:rect.size))
pet.imageScaling = .scaleProportionallyUpOrDown
panel.contentView = pet
panel.orderFrontRegardless()
pet.play(3, startup:true)
DispatchQueue.main.async {
    if panel.isVisible { FileHandle.standardError.write(Data("[Lanshao] Desktop pet ready\n".utf8)) }
}
if !args.contains("--preview") {
    DispatchQueue.global().async {
        while let line = readLine() {
            if let n = Int(line), (0..<9).contains(n) { DispatchQueue.main.async { pet.receive(n) } }
        }
        DispatchQueue.main.async { NSApp.terminate(nil) }
    }
}
app.run()

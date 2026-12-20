// Windows desktop companion. Build with the .NET Framework compiler in Windows.
using System;
using System.IO;
using System.Threading;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Media.Imaging;
using System.Windows.Threading;

class Companion : Window {
    static readonly int[] Counts = {6,8,8,4,5,8,6,6,6};
    static readonly int[] Delay = {360,105,105,210,120,155,200,160,150};
    static readonly string[] Labels = {
        "待机 - Idle", "右跑 - Run right", "左跑 - Run left", "挥手 - Wave",
        "写轮眼 - Sharingan", "出错 - Error", "等待 - Waiting", "工作 - Working", "审阅 - Review"
    };
    readonly BitmapSource[][] frames = new BitmapSource[9][];
    readonly Image sprite = new Image();
    readonly DispatcherTimer timer = new DispatcherTimer();
    readonly DispatcherTimer restore = new DispatcherTimer();
    int row = -1, step, task;
    Point anchor;
    bool dragging, greeting;

    Companion(string path) {
        var sheet = new BitmapImage(new Uri(Path.GetFullPath(path)));
        if (sheet.PixelWidth != 1536 || sheet.PixelHeight != 1872)
            throw new InvalidDataException("Expected a 1536 x 1872 sprite sheet.");
        for (int r = 0; r < Counts.Length; r++) {
            frames[r] = new BitmapSource[Counts[r]];
            for (int i = 0; i < Counts[r]; i++)
                frames[r][i] = new CroppedBitmap(sheet, new Int32Rect(i*192,r*208,192,208));
        }
        WindowStyle = WindowStyle.None;
        AllowsTransparency = true;
        Background = Brushes.Transparent;
        Topmost = true;
        ShowActivated = false;
        ShowInTaskbar = false;
        ResizeMode = ResizeMode.NoResize;
        Width = 144;
        Height = 156;
        Left = SystemParameters.WorkArea.Right - Width - 24;
        Top = SystemParameters.WorkArea.Bottom - Height - 64;
        Content = sprite;
        timer.Tick += delegate { Tick(); };
        restore.Interval = TimeSpan.FromMilliseconds(2400);
        restore.Tick += delegate { restore.Stop(); greeting = false; if (!dragging) Display(task); };
        ContextMenu = new ContextMenu();
        for (int i = 0; i < Labels.Length; i++) {
            int n = i;
            var item = new MenuItem { Header = Labels[n] };
            item.Click += delegate { Play(n); };
            ContextMenu.Items.Add(item);
        }
        ContextMenu.Items.Add(new Separator());
        var quit = new MenuItem { Header = "退出桌宠 - Quit pet" };
        quit.Click += delegate { Close(); };
        ContextMenu.Items.Add(quit);
        MouseLeftButtonDown += delegate(object sender, MouseButtonEventArgs e) {
            anchor = e.GetPosition(this);
            CaptureMouse();
        };
        MouseMove += delegate(object sender, MouseEventArgs e) {
            if (!IsMouseCaptured || e.LeftButton != MouseButtonState.Pressed) return;
            Vector offset = e.GetPosition(this) - anchor;
            if (!dragging && offset.Length < 4) return;
            dragging = true;
            greeting = false;
            restore.Stop();
            Display(offset.X < 0 ? 2 : 1);
            Left += offset.X;
            Top += offset.Y;
        };
        MouseLeftButtonUp += delegate {
            bool clicked = !dragging;
            ReleaseMouseCapture();
            if (clicked) Play(3);
        };
        LostMouseCapture += delegate {
            if (dragging) { dragging = false; Display(task); }
        };
        Closed += delegate { timer.Stop(); restore.Stop(); };
    }

    void Display(int n) {
        if (row == n) return;
        row = n;
        step = 0;
        Tick();
    }
    void Tick() {
        bool flash = row == 8 && step == 5;
        sprite.Source = flash ? frames[4][2] : frames[row][step % Counts[row]];
        timer.Interval = TimeSpan.FromMilliseconds(flash ? 280 : Delay[row]);
        step++;
        timer.Start();
    }
    void Play(int n, bool startup = false) {
        greeting = startup;
        row = -1; // Restart an explicit preview even on the same row.
        restore.Stop();
        Display(n);
        restore.Start();
    }
    void Receive(int n) {
        if (n == 5) { Play(n); return; }
        task = n;
        if (greeting && n != 0) {
            restore.Stop();
            greeting = false;
        }
        if (!dragging && !restore.IsEnabled) Display(task);
    }
    void ReadEvents() {
        string line;
        while ((line = Console.ReadLine()) != null) {
            int n;
            if (int.TryParse(line, out n) && n >= 0 && n < Counts.Length)
                Dispatcher.BeginInvoke(new Action<int>(Receive), n);
        }
        Dispatcher.BeginInvoke(new Action(Close));
    }
    void Check() {
        for (int n = 0; n < Counts.Length; n++) {
            Display(n);
            for (int i = 0; i < Counts[n]*3; i++) {
                bool flash = n == 8 && i == 5;
                if (sprite.Source != (flash ? frames[4][2] : frames[n][i % Counts[n]]) ||
                    timer.Interval.TotalMilliseconds != (flash ? 280 : Delay[n]))
                    throw new Exception("Frame or timing mismatch");
                Tick();
            }
        }
        foreach (int state in new int[] {7, 8, 6}) {
            Play(3, true);
            Receive(0);
            if (row != 3) throw new Exception("Idle interrupted greeting");
            Receive(state);
            if (row != state || restore.IsEnabled) throw new Exception("Greeting blocked task");
            Receive(0);
            if (row != 0) throw new Exception("Did not return to idle");
        }
        Play(8);
        Receive(7);
        if (row != 8 || task != 7) throw new Exception("Lost manual preview");
        Tick();
        Play(8);
        if (step != 1) throw new Exception("Preview did not restart");
        restore.Stop();
        timer.Stop();
        Console.WriteLine("57 frames, one Sharingan flash per review");
    }
    [STAThread]
    static int Main(string[] args) {
        try {
            var pet = new Companion(args[0]);
            if (args.Length > 1 && args[1] == "--check") { pet.Check(); return 0; }
            pet.ContentRendered += delegate {
                Console.Error.WriteLine("[Lanshao] Desktop pet ready");
                if (args.Length == 1) new Thread(pet.ReadEvents) { IsBackground = true }.Start();
            };
            pet.Play(3, true);
            new Application().Run(pet);
            return 0;
        } catch (Exception e) {
            Console.Error.WriteLine(e.Message);
            return 1;
        }
    }
}

// Popielna Msza - launcher (Windows). Kompilowany w CI przez csc (C# 5, .NET Framework 4).
// 1) sprawdza na GitHub Releases najnowsza wersje, 2) jesli jest nowsza: pobiera PopielnaMsza-Setup.exe
//    i uruchamia go cicho (/SILENT /CLOSEAPPLICATIONS), po czym sie konczy (instalator sam odpala gre),
// 3) w przeciwnym razie od razu startuje UZDoom z plikiem gry.
// Parametry: --no-update (pomija sprawdzanie), reszta jest przekazywana do UZDoom (np. +map MAP06).
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.Net;
using System.Text.RegularExpressions;
using System.Windows.Forms;

static class Launcher
{
    const string Repo = "grzybior/popielna-msza";
    const string SetupName = "PopielnaMsza-Setup.exe";

    [STAThread]
    static int Main(string[] args)
    {
        string dir = AppDomain.CurrentDomain.BaseDirectory;
        bool noUpdate = false;
        List<string> extra = new List<string>();
        foreach (string a in args) { if (a == "--no-update") noUpdate = true; else extra.Add(a); }

        if (!noUpdate)
        {
            try { if (TryUpdate(dir)) return 0; } catch (Exception) { }
        }
        return Start(dir, extra);
    }

    static int Start(string dir, List<string> extra)
    {
        string exe = Path.Combine(dir, "uzdoom.exe");
        string iwad = Path.Combine(dir, "freedoom2.wad");
        string pk3 = Path.Combine(dir, "popielna_msza.pk3");
        if (!File.Exists(exe) || !File.Exists(iwad) || !File.Exists(pk3))
        {
            MessageBox.Show("Brakuje plików gry (uzdoom.exe, freedoom2.wad lub popielna_msza.pk3).\nZainstaluj grę ponownie.", "Popielna Msza", MessageBoxButtons.OK, MessageBoxIcon.Error);
            return 1;
        }
        string a = "-iwad \"" + iwad + "\" -file \"" + pk3 + "\"";
        foreach (string x in extra) a += " " + (x.IndexOf(' ') >= 0 ? "\"" + x + "\"" : x);
        ProcessStartInfo psi = new ProcessStartInfo(exe, a);
        psi.WorkingDirectory = dir;
        psi.UseShellExecute = false;
        Process.Start(psi);
        return 0;
    }

    static Version Parse(string s)
    {
        Version v;
        return Version.TryParse((s ?? "").Trim().TrimStart('v', 'V'), out v) ? v : new Version(0, 0);
    }

    // true = uruchomiono instalator aktualizacji (launcher ma sie zakonczyc)
    static bool TryUpdate(string dir)
    {
        ServicePointManager.SecurityProtocol = (SecurityProtocolType)3072; // TLS 1.2
        string local = "0";
        string vf = Path.Combine(dir, "wersja.txt");
        if (File.Exists(vf)) local = File.ReadAllText(vf).Trim();

        HttpWebRequest rq = (HttpWebRequest)WebRequest.Create("https://api.github.com/repos/" + Repo + "/releases/latest");
        rq.UserAgent = "PopielnaMsza-Launcher";
        rq.Timeout = 6000; rq.ReadWriteTimeout = 6000;
        string json;
        using (WebResponse rs = rq.GetResponse())
        using (StreamReader sr = new StreamReader(rs.GetResponseStream()))
            json = sr.ReadToEnd();

        Match tag = Regex.Match(json, "\"tag_name\"\\s*:\\s*\"([^\"]+)\"");
        Match url = Regex.Match(json, "\"browser_download_url\"\\s*:\\s*\"([^\"]*" + Regex.Escape(SetupName) + ")\"");
        if (!tag.Success || !url.Success) return false;
        if (Parse(tag.Groups[1].Value) <= Parse(local)) return false;

        string setup = Path.Combine(Path.GetTempPath(), SetupName);
        if (!Download(url.Groups[1].Value, setup, tag.Groups[1].Value)) return false;

        ProcessStartInfo psi = new ProcessStartInfo(setup, "/SILENT /CLOSEAPPLICATIONS /SUPPRESSMSGBOXES /NORESTART /LAUNCH=1 /DIR=\"" + dir.TrimEnd('\\') + "\"");
        psi.UseShellExecute = true;
        Process.Start(psi);
        return true;
    }

    static bool Download(string url, string target, string ver)
    {
        bool ok = false;
        Form f = new Form();
        f.Text = "Popielna Msza";
        f.FormBorderStyle = FormBorderStyle.FixedDialog;
        f.StartPosition = FormStartPosition.CenterScreen;
        f.MaximizeBox = false; f.MinimizeBox = false; f.ControlBox = false;
        f.ClientSize = new Size(380, 80);
        Label l = new Label(); l.Text = "Pobieranie aktualizacji " + ver + "..."; l.SetBounds(12, 12, 356, 20);
        ProgressBar p = new ProgressBar(); p.SetBounds(12, 40, 356, 22); p.Maximum = 100;
        f.Controls.Add(l); f.Controls.Add(p);
        string tmp = target + ".part";
        WebClient wc = new WebClient();
        wc.Headers.Add("User-Agent", "PopielnaMsza-Launcher");
        wc.DownloadProgressChanged += delegate (object s, DownloadProgressChangedEventArgs e) { p.Value = e.ProgressPercentage; };
        wc.DownloadFileCompleted += delegate (object s, System.ComponentModel.AsyncCompletedEventArgs e)
        {
            ok = (e.Error == null && !e.Cancelled);
            f.Close();
        };
        f.Shown += delegate (object s, EventArgs e) { wc.DownloadFileAsync(new Uri(url), tmp); };
        Application.EnableVisualStyles();
        Application.Run(f);
        if (ok)
        {
            try { if (File.Exists(target)) File.Delete(target); File.Move(tmp, target); } catch (Exception) { ok = false; }
        }
        return ok;
    }
}

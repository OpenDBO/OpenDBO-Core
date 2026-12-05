using System;
using System.Collections.Generic;
using System.Drawing;
using System.IO;
using System.Linq;
using System.Threading;
using System.Threading.Tasks;
using System.Windows.Forms;

namespace MiHaeng4
{
    /// <summary>
    /// MiHaeng4's window: quest sheets to quest text XML, quest text XML to table_quest_text_data.rdf and back,
    /// with [name] tags turned into ids (or into the names of another language) from table_text_all_data.rdf.
    /// </summary>
    public sealed class MainForm : Form
    {
        private const string DefaultTextAll = @"data\table_text_all_data.rdf";
        private const string MergedXmlName = "Table_Quest_Text_Data.xml";
        private const string MergedRdfName = "table_quest_text_data.rdf";

        private readonly TextBox m_textAll = new TextBox { Dock = DockStyle.Fill };
        private readonly TextBox m_textAllSecond = new TextBox { Dock = DockStyle.Fill };
        private readonly Label m_names = new Label { AutoSize = true, ForeColor = SystemColors.GrayText, Anchor = AnchorStyles.Left };
        private readonly ListView m_sheets = CreateFileList();
        private readonly ListView m_xmls = CreateFileList();
        private readonly CheckBox m_sheetTags = new CheckBox { Text = "Turn [name] tags into [npc = \"id\"] tags", AutoSize = true, Checked = true };
        private readonly ListView m_log = new ListView { Dock = DockStyle.Fill, View = View.Details, FullRowSelect = true, GridLines = true };
        private readonly TabControl m_tabs = new TabControl { Dock = DockStyle.Fill };
        private readonly TabPage m_logPage = new TabPage("Log");
        private readonly ProgressBar m_progress = new ProgressBar { Dock = DockStyle.Fill, Height = 18 };
        private readonly Label m_status = new Label { Dock = DockStyle.Fill, AutoEllipsis = true, TextAlign = ContentAlignment.MiddleLeft };
        private readonly List<Control> m_workControls = new List<Control>();
        private readonly Dictionary<string, Tuple<DateTime, TextAllTable>> m_tables = new Dictionary<string, Tuple<DateTime, TextAllTable>>(StringComparer.OrdinalIgnoreCase);
        private bool m_working;

        public MainForm()
        {
            Text = "MiHaeng4 - quest text converter";
            Icon = Icon.ExtractAssociatedIcon(Application.ExecutablePath);
            Width = 1000;
            Height = 700;
            StartPosition = FormStartPosition.CenterScreen;
            AutoScaleMode = AutoScaleMode.Font;

            m_log.Columns.Add("Time", 80);
            m_log.Columns.Add("Message", 2000);
            m_logPage.Controls.Add(m_log);

            m_tabs.TabPages.Add(CreateSheetPage());
            m_tabs.TabPages.Add(CreateXmlPage());
            m_tabs.TabPages.Add(m_logPage);

            var bottom = new TableLayoutPanel { Dock = DockStyle.Bottom, ColumnCount = 2, Height = 28, Padding = new Padding(4, 2, 4, 4) };
            bottom.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 70));
            bottom.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 30));
            bottom.Controls.Add(m_status, 0, 0);
            bottom.Controls.Add(m_progress, 1, 0);

            Controls.Add(m_tabs);
            Controls.Add(CreateNamesGroup());
            Controls.Add(bottom);

            LoadSettings();
            FormClosing += (s, e) =>
            {
                if (m_working)
                {
                    e.Cancel = true;
                    return;
                }

                SaveSettings();
            };
        }

        //////////////////////////////////////////////////////////////////////
        // window

        private static ListView CreateFileList()
        {
            var list = new ListView { Dock = DockStyle.Fill, View = View.Details, CheckBoxes = true, FullRowSelect = true, HideSelection = false };
            ColumnHeader column = list.Columns.Add("File", 600);
            list.ClientSizeChanged += (s, e) => column.Width = Math.Max(200, list.ClientSize.Width - 4);
            return list;
        }

        private Control CreateNamesGroup()
        {
            var group = new GroupBox { Text = "Names for [name] tags", Dock = DockStyle.Top, Height = 110, Padding = new Padding(8, 4, 8, 4) };
            var layout = new TableLayoutPanel { Dock = DockStyle.Fill, ColumnCount = 3 };
            layout.ColumnStyles.Add(new ColumnStyle(SizeType.AutoSize));
            layout.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 100));
            layout.ColumnStyles.Add(new ColumnStyle(SizeType.AutoSize));

            AddPathRow(layout, "Text table (table_text_all_data.rdf)", m_textAll);
            AddPathRow(layout, "Text table of another language (optional)", m_textAllSecond);
            layout.Controls.Add(m_names);
            layout.SetColumnSpan(m_names, 3);
            m_names.Text = "The names of npcs, mobs, objects, places, items, quest items, skills and etc texts are looked up in the text table.";

            group.Controls.Add(layout);
            return group;
        }

        private void AddPathRow(TableLayoutPanel layout, string label, TextBox box)
        {
            var browse = new Button { Text = "...", Width = 32, Height = box.Height };
            browse.Click += (s, e) =>
            {
                string path = AskOpen("Text tables (*.rdf)|*.rdf|All files (*.*)|*.*", box.Text, false).FirstOrDefault();
                if (path != null)
                    box.Text = path;
            };
            layout.Controls.Add(new Label { Text = label, AutoSize = true, Anchor = AnchorStyles.Left });
            layout.Controls.Add(box);
            layout.Controls.Add(browse);
            m_workControls.Add(browse);
        }

        private TabPage CreateSheetPage()
        {
            var page = new TabPage("Quest sheets");
            var buttons = CreateButtonColumn(
                Tuple.Create<string, Action>("Add sheets...", () => AddFiles(m_sheets, "Quest sheets (*.xls;*.xlsx)|*.xls;*.xlsx|All files (*.*)|*.*")),
                Tuple.Create<string, Action>("Remove checked", () => RemoveChecked(m_sheets)),
                Tuple.Create<string, Action>("Check all / none", () => ToggleChecks(m_sheets)),
                Tuple.Create<string, Action>("Clear", () => m_sheets.Items.Clear()),
                null,
                Tuple.Create<string, Action>("Convert to XML", async () => await ConvertSheetsAsync(Checked(m_sheets), m_sheetTags.Checked)),
                null,
                Tuple.Create<string, Action>("Rewrite tags in the sheets", async () => await RewriteSheetTagsAsync(Checked(m_sheets), false, true)),
                Tuple.Create<string, Action>("Translate tag names in the sheets", async () => await RewriteSheetTagsAsync(Checked(m_sheets), true, true)));

            var help = new Label
            {
                Dock = DockStyle.Bottom,
                Height = 64,
                ForeColor = SystemColors.GrayText,
                Text = "Convert to XML writes <sheet>.xml next to each checked sheet and adds it to the quest text XML list. A sheet has a quest per row: "
                     + "the id prefix in column B and the texts in fixed columns (prefix + 01, 02...); a sheet named \"(Special)\" has the id in column B and the text in C and H. "
                     + "Rewriting the sheets saves them: [Name] becomes [npc = \"id\"], or the name in the other language. Excel is needed for the sheets.",
            };

            var panel = new Panel { Dock = DockStyle.Fill, Padding = new Padding(4) };
            panel.Controls.Add(m_sheets);
            panel.Controls.Add(new Panel { Dock = DockStyle.Bottom, Height = 28, Controls = { m_sheetTags } });
            panel.Controls.Add(help);
            m_sheetTags.Location = new Point(2, 6);
            page.Controls.Add(panel);
            page.Controls.Add(buttons);
            return page;
        }

        private TabPage CreateXmlPage()
        {
            var page = new TabPage("Quest text XML");
            var buttons = CreateButtonColumn(
                Tuple.Create<string, Action>("Add XML...", () => AddFiles(m_xmls, "Quest text XML (*.xml)|*.xml|All files (*.*)|*.*")),
                Tuple.Create<string, Action>("Remove checked", () => RemoveChecked(m_xmls)),
                Tuple.Create<string, Action>("Check all / none", () => ToggleChecks(m_xmls)),
                Tuple.Create<string, Action>("Clear", () => m_xmls.Items.Clear()),
                null,
                Tuple.Create<string, Action>("Merge into one XML...", async () =>
                {
                    List<string> files = Checked(m_xmls);
                    string output = files.Count > 0 ? AskSave("Quest text XML (*.xml)|*.xml", files[0], MergedXmlName) : null;
                    if (output != null)
                        await MergeXmlAsync(files, output);
                }),
                Tuple.Create<string, Action>("Convert each to RDF", async () => await ConvertEachToRdfAsync(Checked(m_xmls))),
                Tuple.Create<string, Action>("Merge into one RDF...", async () =>
                {
                    List<string> files = Checked(m_xmls);
                    string output = files.Count > 0 ? AskSave("Quest text table (*.rdf)|*.rdf", files[0], MergedRdfName) : null;
                    if (output != null)
                        await MergeRdfAsync(files, output);
                }),
                null,
                Tuple.Create<string, Action>("RDF to XML...", async () =>
                {
                    string rdf = AskOpen("Quest text table (*.rdf)|*.rdf|All files (*.*)|*.*", null, false).FirstOrDefault();
                    string xml = rdf != null ? AskSave("Quest text XML (*.xml)|*.xml", rdf, Path.GetFileNameWithoutExtension(rdf) + ".xml") : null;
                    if (xml != null)
                        await ExportRdfAsync(rdf, xml);
                }));

            var help = new Label
            {
                Dock = DockStyle.Bottom,
                Height = 48,
                ForeColor = SystemColors.GrayText,
                Text = "The client reads data\\table_quest_text_data.rdf. When an id is in it twice, the client keeps the first text; MiHaeng4 lists such ids in the log. "
                     + "RDF to XML turns a quest text table back into XML, to edit it or to merge it with new texts.",
            };

            var panel = new Panel { Dock = DockStyle.Fill, Padding = new Padding(4) };
            panel.Controls.Add(m_xmls);
            panel.Controls.Add(help);
            page.Controls.Add(panel);
            page.Controls.Add(buttons);
            return page;
        }

        private FlowLayoutPanel CreateButtonColumn(params Tuple<string, Action>[] buttons)
        {
            var column = new FlowLayoutPanel { Dock = DockStyle.Right, Width = 210, FlowDirection = FlowDirection.TopDown, WrapContents = false, Padding = new Padding(4) };
            foreach (Tuple<string, Action> item in buttons)
            {
                if (item == null)
                {
                    column.Controls.Add(new Label { Height = 10, Width = 1 });
                    continue;
                }

                Action action = item.Item2;
                var button = new Button { Text = item.Item1, Width = 196, Height = 28 };
                button.Click += (s, e) => action();
                column.Controls.Add(button);
                m_workControls.Add(button);
            }

            return column;
        }

        //////////////////////////////////////////////////////////////////////
        // lists and settings

        private static List<string> Checked(ListView list)
        {
            return list.CheckedItems.Cast<ListViewItem>().Select(item => item.Text).ToList();
        }

        private void AddFiles(ListView list, string filter)
        {
            foreach (string path in AskOpen(filter, null, true))
                AddFile(list, path, true);
        }

        private static void AddFile(ListView list, string path, bool check)
        {
            ListViewItem item = list.Items.Cast<ListViewItem>().FirstOrDefault(i => string.Equals(i.Text, path, StringComparison.OrdinalIgnoreCase));
            if (item == null)
                item = list.Items.Add(path);
            item.Checked = check || item.Checked;
        }

        private static void RemoveChecked(ListView list)
        {
            foreach (ListViewItem item in list.CheckedItems.Cast<ListViewItem>().ToList())
                list.Items.Remove(item);
        }

        private static void ToggleChecks(ListView list)
        {
            bool check = list.CheckedItems.Count == 0;
            foreach (ListViewItem item in list.Items)
                item.Checked = check;
        }

        private void LoadSettings()
        {
            m_textAll.Text = IniFile.Read("NAMES", "TEXTALL", DefaultTextAll);
            m_textAllSecond.Text = IniFile.Read("NAMES", "TEXTALL_SECOND", string.Empty);
            m_sheetTags.Checked = IniFile.Read("SHEETS", "TAGS", "1") == "1";
            foreach (string path in IniFile.ReadList("SHEETS"))
                AddFile(m_sheets, path, false);
            foreach (string path in IniFile.ReadList("XML"))
                AddFile(m_xmls, path, false);
        }

        private void SaveSettings()
        {
            IniFile.Write("NAMES", "TEXTALL", m_textAll.Text);
            IniFile.Write("NAMES", "TEXTALL_SECOND", m_textAllSecond.Text);
            IniFile.WriteList("SHEETS", m_sheets.Items.Cast<ListViewItem>().Select(item => item.Text).ToList());
            IniFile.Write("SHEETS", "TAGS", m_sheetTags.Checked ? "1" : "0");
            IniFile.WriteList("XML", m_xmls.Items.Cast<ListViewItem>().Select(item => item.Text).ToList());
        }

        private IEnumerable<string> AskOpen(string filter, string current, bool multiple)
        {
            using (var dialog = new OpenFileDialog { Filter = filter, Multiselect = multiple })
            {
                string resolved = IniFile.Resolve(current);
                if (resolved != null && Directory.Exists(Path.GetDirectoryName(resolved)))
                    dialog.InitialDirectory = Path.GetDirectoryName(resolved);

                return dialog.ShowDialog(this) == DialogResult.OK ? dialog.FileNames : new string[0];
            }
        }

        private string AskSave(string filter, string nextTo, string name)
        {
            using (var dialog = new SaveFileDialog { Filter = filter, FileName = name, OverwritePrompt = true })
            {
                if (nextTo != null && Directory.Exists(Path.GetDirectoryName(nextTo)))
                    dialog.InitialDirectory = Path.GetDirectoryName(nextTo);

                return dialog.ShowDialog(this) == DialogResult.OK ? dialog.FileName : null;
            }
        }

        //////////////////////////////////////////////////////////////////////
        // work

        /// <summary>Converts quest sheets to XML next to them and adds the XML to the list.</summary>
        public Task ConvertSheetsAsync(IList<string> sheets, bool convertTags)
        {
            if (!HasFiles(sheets))
                return Task.CompletedTask;

            TextAllTable names = null;
            if (convertTags && (names = GetTable(m_textAll.Text, "the text table")) == null)
                return Task.CompletedTask;

            var written = new List<string>();
            return RunAsync("Converting the quest sheets", work =>
            {
                using (var excel = new ExcelSession())
                {
                    foreach (string sheet in sheets)
                    {
                        work.Status("Reading " + Path.GetFileName(sheet));
                        List<QuestText> texts = QuestSheet.Read(excel, sheet, work.Progress);
                        string tagNote = string.Empty;
                        if (names != null)
                        {
                            var converter = new TagConverter(names, null);
                            foreach (QuestText text in texts)
                                text.Text = converter.Convert(text.Text);
                            tagNote = string.Format(", {0} tag(s) turned into ids", converter.Converted);
                            LogMissing(work, sheet, converter);
                        }

                        string xml = Path.ChangeExtension(sheet, ".xml");
                        QuestTextXml.Write(xml, texts);
                        written.Add(xml);
                        work.Log(string.Format("{0}: {1} text(s) written to {2}{3}", Path.GetFileName(sheet), texts.Count, Path.GetFileName(xml), tagNote));
                    }
                }
            }, () =>
            {
                foreach (string xml in written)
                    AddFile(m_xmls, xml, true);
            });
        }

        /// <summary>Rewrites the [name] tags of quest sheets: into ids, or into the names of the second text table.</summary>
        public Task RewriteSheetTagsAsync(IList<string> sheets, bool translate, bool confirm)
        {
            if (!HasFiles(sheets))
                return Task.CompletedTask;

            TextAllTable names = GetTable(m_textAll.Text, "the text table");
            if (names == null)
                return Task.CompletedTask;

            TextAllTable target = null;
            if (translate && (target = GetTable(m_textAllSecond.Text, "the text table of the other language")) == null)
                return Task.CompletedTask;

            if (confirm && MessageBox.Show(this, string.Format("Rewrite the tags of {0} sheet(s) and save them?", sheets.Count), Text, MessageBoxButtons.OKCancel, MessageBoxIcon.Question) != DialogResult.OK)
                return Task.CompletedTask;

            return RunAsync(translate ? "Translating the tag names of the sheets" : "Rewriting the tags of the sheets", work =>
            {
                using (var excel = new ExcelSession())
                {
                    foreach (string sheet in sheets)
                    {
                        work.Status("Rewriting " + Path.GetFileName(sheet));
                        var converter = new TagConverter(names, target);
                        int cells = QuestSheet.ConvertTags(excel, sheet, converter, work.Progress);
                        work.Log(string.Format("{0}: {1} tag(s) rewritten in {2} cell(s){3}", Path.GetFileName(sheet), converter.Converted, cells, cells > 0 ? ", saved" : ", nothing to save"));
                        LogMissing(work, sheet, converter);
                    }
                }
            }, null);
        }

        public Task MergeXmlAsync(IList<string> xmls, string output)
        {
            if (!HasFiles(xmls))
                return Task.CompletedTask;

            return RunAsync("Merging the XML", work =>
            {
                List<QuestText> texts = ReadXmls(work, xmls);
                QuestTextXml.Write(output, texts);
                work.Log(string.Format("{0} text(s) of {1} file(s) merged into {2}", texts.Count, xmls.Count, output));
            }, () => AddFile(m_xmls, output, false));
        }

        public Task ConvertEachToRdfAsync(IList<string> xmls)
        {
            if (!HasFiles(xmls))
                return Task.CompletedTask;

            return RunAsync("Converting the XML to RDF", work =>
            {
                foreach (string xml in xmls)
                {
                    List<QuestText> texts = ReadXmls(work, new[] { xml });
                    string rdf = Path.ChangeExtension(xml, ".rdf");
                    QuestTextRdf.Write(rdf, texts);
                    work.Log(string.Format("{0}: {1} text(s) written to {2}", Path.GetFileName(xml), texts.Count, Path.GetFileName(rdf)));
                }
            }, null);
        }

        public Task MergeRdfAsync(IList<string> xmls, string output)
        {
            if (!HasFiles(xmls))
                return Task.CompletedTask;

            return RunAsync("Merging the XML into one RDF", work =>
            {
                List<QuestText> texts = ReadXmls(work, xmls);
                QuestTextRdf.Write(output, texts);
                work.Log(string.Format("{0} text(s) of {1} file(s) written to {2}", texts.Count, xmls.Count, output));
            }, null);
        }

        public Task ExportRdfAsync(string rdf, string xml)
        {
            return RunAsync("Turning the RDF into XML", work =>
            {
                work.Status("Reading " + Path.GetFileName(rdf));
                List<QuestText> texts = QuestTextRdf.Read(rdf);
                LogDuplicates(work, Path.GetFileName(rdf), texts);
                QuestTextXml.Write(xml, texts);
                work.Log(string.Format("{0}: {1} text(s) written to {2}", Path.GetFileName(rdf), texts.Count, xml));
            }, () => AddFile(m_xmls, xml, false));
        }

        private static List<QuestText> ReadXmls(Worker work, IList<string> xmls)
        {
            var texts = new List<QuestText>();
            for (int i = 0; i < xmls.Count; ++i)
            {
                work.Status("Reading " + Path.GetFileName(xmls[i]));
                work.Progress(i, xmls.Count);
                texts.AddRange(QuestTextXml.Read(xmls[i]));
            }

            work.Progress(xmls.Count, xmls.Count);
            LogDuplicates(work, xmls.Count == 1 ? Path.GetFileName(xmls[0]) : "the merged files", texts);
            return texts;
        }

        private static void LogDuplicates(Worker work, string place, List<QuestText> texts)
        {
            List<string> duplicates = QuestTextRdf.FindDuplicates(texts);
            if (duplicates.Count > 0)
                work.Log(string.Format("{0}: {1} id(s) are there more than once, the client keeps their first text: {2}", place, duplicates.Count, Shorten(duplicates)));
        }

        private static void LogMissing(Worker work, string sheet, TagConverter converter)
        {
            if (converter.Missing.Count > 0)
                work.Log(string.Format("{0}: {1} tag(s) not found in the text table, kept as they are: {2}", Path.GetFileName(sheet), converter.Missing.Count, Shorten(converter.Missing)));
        }

        private static string Shorten(IEnumerable<string> values)
        {
            List<string> list = values.Take(21).ToList();
            return string.Join(", ", list.Take(20)) + (list.Count > 20 ? "..." : string.Empty);
        }

        private bool HasFiles(ICollection<string> files)
        {
            if (files.Count > 0)
                return true;

            MessageBox.Show(this, "Check the files to work on first.", Text, MessageBoxButtons.OK, MessageBoxIcon.Information);
            return false;
        }

        /// <summary>The text table at a path of the settings, read again when the file changed.</summary>
        private TextAllTable GetTable(string setting, string what)
        {
            string path = IniFile.Resolve(setting);
            if (path == null || !File.Exists(path))
            {
                MessageBox.Show(this, "Choose " + what + " first (table_text_all_data.rdf of the client's data folder).", Text, MessageBoxButtons.OK, MessageBoxIcon.Information);
                return null;
            }

            DateTime written = File.GetLastWriteTimeUtc(path);
            Tuple<DateTime, TextAllTable> cached;
            if (m_tables.TryGetValue(path, out cached) && cached.Item1 == written)
                return cached.Item2;

            try
            {
                Cursor = Cursors.WaitCursor;
                TextAllTable table = TextAllTable.Load(path);
                m_tables[path] = Tuple.Create(written, table);
                AddLog(string.Format("{0}: {1} names", path, table.NameCount));
                return table;
            }
            catch (Exception ex)
            {
                MessageBox.Show(this, "Can not read " + path + ":\n" + ex.Message, Text, MessageBoxButtons.OK, MessageBoxIcon.Error);
                return null;
            }
            finally
            {
                Cursor = Cursors.Default;
            }
        }

        /// <summary>Progress, status and log of a job running on its own thread.</summary>
        public sealed class Worker
        {
            private readonly MainForm m_form;

            internal Worker(MainForm form)
            {
                m_form = form;
            }

            public void Progress(int value, int maximum)
            {
                m_form.BeginInvoke((Action)(() =>
                {
                    m_form.m_progress.Maximum = Math.Max(1, maximum);
                    m_form.m_progress.Value = Math.Max(0, Math.Min(value, m_form.m_progress.Maximum));
                }));
            }

            public void Status(string text)
            {
                m_form.BeginInvoke((Action)(() => m_form.m_status.Text = text));
            }

            public void Log(string text)
            {
                m_form.BeginInvoke((Action)(() => m_form.AddLog(text)));
            }
        }

        /// <summary>
        /// Runs a job on its own (STA, for Excel) thread with the buttons disabled; <paramref name="done"/> runs on the
        /// window's thread when it succeeded. A failure is logged and shown.
        /// </summary>
        private async Task RunAsync(string title, Action<Worker> job, Action done)
        {
            if (m_working)
                return;

            SetWorking(true);
            m_status.Text = title + "...";
            m_progress.Value = 0;
            var worker = new Worker(this);
            var completion = new TaskCompletionSource<Exception>();
            var thread = new Thread(() =>
            {
                try
                {
                    job(worker);
                    completion.SetResult(null);
                }
                catch (Exception ex)
                {
                    completion.SetResult(ex);
                }
            });
            thread.SetApartmentState(ApartmentState.STA);
            thread.IsBackground = true;
            thread.Start();

            Exception error = await completion.Task;
            SetWorking(false);
            if (error == null)
            {
                if (done != null)
                    done();
                m_status.Text = title + ": done.";
                m_progress.Value = m_progress.Maximum;
                return;
            }

            AddLog(title + " failed: " + error.Message);
            m_status.Text = title + ": failed.";
            MessageBox.Show(this, title + " failed:\n" + error.Message, Text, MessageBoxButtons.OK, MessageBoxIcon.Error);
        }

        private void SetWorking(bool working)
        {
            m_working = working;
            UseWaitCursor = working;
            foreach (Control control in m_workControls)
                control.Enabled = !working;
        }

        private void AddLog(string message)
        {
            var item = new ListViewItem(DateTime.Now.ToLongTimeString());
            item.SubItems.Add(message);
            m_log.Items.Add(item);
            item.EnsureVisible();
            m_logPage.Text = "Log (" + m_log.Items.Count + ")";
        }
    }
}

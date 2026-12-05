using System;
using System.Collections.Generic;
using System.Data;
using System.Drawing;
using System.IO;
using System.Linq;
using System.Text;
using System.Windows.Forms;

namespace Babidi
{
    /// <summary>
    /// Babidi's window: the client and server messages in grids, the files they come from, and a log.
    /// </summary>
    public sealed class MainForm : Form
    {
        private sealed class SetView
        {
            public MessageSet Set;
            public DataGridView Grid;
            public TabPage Page;
            public string Section;
            public TextBox[] Paths;     // text, message types, second language, notes
        }

        private static readonly string[] s_pathKeys = { "TEXT", "TYPES", "SECOND", "NOTES" };
        private static readonly string[] s_pathLabels = { "Text file", "Message type file", "Second language (optional)", "Notes (optional)" };

        private readonly SetView m_client;
        private readonly SetView m_server;
        private readonly TabControl m_tabs = new TabControl { Dock = DockStyle.Fill };
        private readonly ListView m_log = new ListView { Dock = DockStyle.Fill, View = View.Details, FullRowSelect = true, GridLines = true };
        private readonly TabPage m_logPage = new TabPage("Log");
        private readonly ToolStripTextBox m_filter = new ToolStripTextBox { Width = 220 };
        private readonly ToolStripStatusLabel m_status = new ToolStripStatusLabel { Spring = true, TextAlign = ContentAlignment.MiddleLeft };
        private FindForm m_find;

        public MainForm()
        {
            Text = "Babidi";
            Width = 1400;
            Height = 850;
            StartPosition = FormStartPosition.CenterScreen;
            AutoScaleMode = AutoScaleMode.Font;
            KeyPreview = true;

            m_client = CreateSetView("Client messages", "CLIENT", new[] { @"language\local_data.dat", @"language\local_msg_type.alm", "", "" });
            m_server = CreateSetView("Server messages", "SERVER", new[] { @"language\local_sync_data.dat", @"language\local_sync_msg_type.alm", "", "" });

            m_log.Columns.Add("Time", 80);
            m_log.Columns.Add("File", 160);
            m_log.Columns.Add("Message", 1000);
            m_logPage.Controls.Add(m_log);

            m_tabs.TabPages.Add(m_client.Page);
            m_tabs.TabPages.Add(m_server.Page);
            m_tabs.TabPages.Add(CreateFilesPage());
            m_tabs.TabPages.Add(m_logPage);
            m_tabs.SelectedIndexChanged += (sender, e) => UpdateStatus();

            var status = new StatusStrip();
            status.Items.Add(m_status);

            Controls.Add(m_tabs);
            Controls.Add(CreateToolBar());
            Controls.Add(CreateMenu());
            Controls.Add(status);

            Load += (sender, e) => LoadAtStart();
            FormClosing += OnFormClosing;
        }

        private SetView ActiveView
        {
            get
            {
                if (m_tabs.SelectedTab == m_server.Page)
                    return m_server;
                return m_tabs.SelectedTab == m_client.Page ? m_client : null;
            }
        }

        //////////////////////////////////////////////////////////////////////
        // window

        private SetView CreateSetView(string title, string section, string[] defaults)
        {
            var view = new SetView
            {
                Set = new MessageSet(title),
                Page = new TabPage(title),
                Section = section,
                Paths = new TextBox[s_pathKeys.Length],
                Grid = new DataGridView
                {
                    Dock = DockStyle.Fill,
                    AllowUserToAddRows = false,
                    AllowUserToDeleteRows = false,
                    AllowUserToResizeRows = false,
                    AutoGenerateColumns = true,
                    SelectionMode = DataGridViewSelectionMode.CellSelect,
                    EditMode = DataGridViewEditMode.EditOnKeystrokeOrF2,
                    RowHeadersWidth = 24,
                    BackgroundColor = SystemColors.Window,
                },
            };

            for (int i = 0; i < s_pathKeys.Length; ++i)
                view.Paths[i] = new TextBox { Dock = DockStyle.Fill, Text = IniFile.Read(section, s_pathKeys[i], defaults[i]) };

            view.Set.Log += AddLog;
            view.Set.DirtyChanged += (sender, e) => UpdateTitle();

            view.Grid.DataBindingComplete += (sender, e) => SetupColumns(view);
            view.Grid.CellFormatting += (sender, e) => FormatCell(view, e);
            view.Grid.CellDoubleClick += (sender, e) =>
            {
                if (e.RowIndex >= 0 && e.ColumnIndex >= 0 && view.Grid.Columns[e.ColumnIndex].Name == MessageSet.ColType)
                    EditMessageType();
            };
            view.Grid.KeyDown += (sender, e) => OnGridKeyDown(view, e);
            view.Grid.DataError += (sender, e) =>
            {
                MessageBox.Show(this, e.Exception.Message, "Babidi", MessageBoxButtons.OK, MessageBoxIcon.Warning);
                e.ThrowException = false;
            };

            view.Page.Controls.Add(view.Grid);
            return view;
        }

        private MenuStrip CreateMenu()
        {
            var menu = new MenuStrip();

            var file = new ToolStripMenuItem("&File");
            file.DropDownItems.Add(new ToolStripMenuItem("Reload &client messages", null, (s, e) => LoadSet(m_client, true)));
            file.DropDownItems.Add(new ToolStripMenuItem("Reload s&erver messages", null, (s, e) => LoadSet(m_server, true)));
            file.DropDownItems.Add(new ToolStripSeparator());
            file.DropDownItems.Add(new ToolStripMenuItem("&Save", null, (s, e) => SaveActive(), Keys.Control | Keys.S));
            file.DropDownItems.Add(new ToolStripMenuItem("Save &all", null, (s, e) => SaveAll(), Keys.Control | Keys.Shift | Keys.S));
            file.DropDownItems.Add(new ToolStripSeparator());
            file.DropDownItems.Add(new ToolStripMenuItem("E&xit", null, (s, e) => Close()));

            var edit = new ToolStripMenuItem("&Edit");
            edit.DropDownItems.Add(new ToolStripMenuItem("&Find...", null, (s, e) => ShowFind(), Keys.Control | Keys.F));
            edit.DropDownItems.Add(new ToolStripMenuItem("Find &next", null, (s, e) => FindNext(), Keys.F3));
            edit.DropDownItems.Add(new ToolStripSeparator());
            edit.DropDownItems.Add(new ToolStripMenuItem("&Message type...", null, (s, e) => EditMessageType(), Keys.Control | Keys.M));
            edit.DropDownItems.Add(new ToolStripMenuItem("&Add message...", null, (s, e) => AddMessage(), Keys.Control | Keys.N));
            edit.DropDownItems.Add(new ToolStripMenuItem("&Remove message", null, (s, e) => RemoveMessage(), Keys.Control | Keys.Delete));
            edit.DropDownItems.Add(new ToolStripSeparator());
            edit.DropDownItems.Add(new ToolStripMenuItem("&Paste down the column", null, (s, e) => PasteDown(), Keys.Control | Keys.Shift | Keys.V));

            var view = new ToolStripMenuItem("&View");
            view.DropDownItems.Add(new ToolStripMenuItem("Sort the column &ascending", null, (s, e) => SortActive(true)));
            view.DropDownItems.Add(new ToolStripMenuItem("Sort the column &descending", null, (s, e) => SortActive(false)));
            view.DropDownItems.Add(new ToolStripMenuItem("&File order", null, (s, e) => SortFileOrder()));

            menu.Items.Add(file);
            menu.Items.Add(edit);
            menu.Items.Add(view);
            MainMenuStrip = menu;
            return menu;
        }

        private ToolStrip CreateToolBar()
        {
            var bar = new ToolStrip { GripStyle = ToolStripGripStyle.Hidden };
            bar.Items.Add(new ToolStripButton("Save", Properties.Resources.save, (s, e) => SaveActive()) { DisplayStyle = ToolStripItemDisplayStyle.Image, ToolTipText = "Save (Ctrl+S)" });
            bar.Items.Add(new ToolStripButton("Save all", Properties.Resources.script_save, (s, e) => SaveAll()) { DisplayStyle = ToolStripItemDisplayStyle.Image, ToolTipText = "Save all (Ctrl+Shift+S)" });
            bar.Items.Add(new ToolStripSeparator());
            bar.Items.Add(new ToolStripButton("Ascending", Properties.Resources.a_sort, (s, e) => SortActive(true)) { DisplayStyle = ToolStripItemDisplayStyle.Image, ToolTipText = "Sort the column ascending" });
            bar.Items.Add(new ToolStripButton("Descending", Properties.Resources.d_sort, (s, e) => SortActive(false)) { DisplayStyle = ToolStripItemDisplayStyle.Image, ToolTipText = "Sort the column descending" });
            bar.Items.Add(new ToolStripButton("File order", Properties.Resources.sort, (s, e) => SortFileOrder()) { DisplayStyle = ToolStripItemDisplayStyle.Image, ToolTipText = "File order" });
            bar.Items.Add(new ToolStripSeparator());
            bar.Items.Add(new ToolStripButton("Message type", Properties.Resources.msgbox, (s, e) => EditMessageType()) { DisplayStyle = ToolStripItemDisplayStyle.Image, ToolTipText = "Message type of the selected message (Ctrl+M)" });
            bar.Items.Add(new ToolStripSeparator());
            bar.Items.Add(new ToolStripLabel("Filter:"));
            bar.Items.Add(m_filter);
            m_filter.TextChanged += (s, e) => ApplyFilter();
            return bar;
        }

        private TabPage CreateFilesPage()
        {
            var page = new TabPage("Files");
            var layout = new TableLayoutPanel { Dock = DockStyle.Fill, ColumnCount = 3, AutoScroll = true, Padding = new Padding(8) };
            layout.ColumnStyles.Add(new ColumnStyle(SizeType.AutoSize));
            layout.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 100));
            layout.ColumnStyles.Add(new ColumnStyle(SizeType.AutoSize));

            foreach (SetView view in new[] { m_client, m_server })
            {
                var title = new Label { Text = view.Set.Name, AutoSize = true, Font = new Font(Font, FontStyle.Bold), Margin = new Padding(3, 12, 3, 3) };
                layout.Controls.Add(title);
                layout.SetColumnSpan(title, 3);

                for (int i = 0; i < s_pathKeys.Length; ++i)
                {
                    TextBox box = view.Paths[i];
                    bool alarm = i == 1;
                    var browse = new Button { Text = "...", Width = 32 };
                    browse.Click += (s, e) => BrowseFile(box, alarm);
                    layout.Controls.Add(new Label { Text = s_pathLabels[i], AutoSize = true, Anchor = AnchorStyles.Left });
                    layout.Controls.Add(box);
                    layout.Controls.Add(browse);
                }

                SetView loadView = view;
                var load = new Button { Text = "Load " + view.Set.Name.ToLowerInvariant(), AutoSize = true };
                load.Click += (s, e) => LoadSet(loadView, true);
                layout.Controls.Add(load);
                layout.SetColumnSpan(load, 3);
            }

            var folder = new Button { Text = "Use a language folder...", AutoSize = true, Margin = new Padding(3, 16, 3, 3) };
            folder.Click += (s, e) => UseLanguageFolder();
            layout.Controls.Add(folder);
            layout.SetColumnSpan(folder, 3);

            var help = new Label
            {
                AutoSize = true,
                ForeColor = SystemColors.GrayText,
                Text = "Relative paths are relative to Babidi's folder. The client reads language\\local_data.dat and local_msg_type.alm (its own messages)\n"
                     + "and language\\local_sync_data.dat and local_sync_msg_type.alm (the server's results). The notes file is Babidi's own: an HTML flag,\n"
                     + "line and length limits and a note per message.",
            };
            layout.Controls.Add(help);
            layout.SetColumnSpan(help, 3);

            page.Controls.Add(layout);
            return page;
        }

        private void SetupColumns(SetView view)
        {
            DataGridView grid = view.Grid;
            if (grid.Columns.Count == 0)
                return;

            SetColumn(grid, MessageSet.ColOrder, "#", 55, true);
            SetColumn(grid, MessageSet.ColKey, "Key", 300, true);
            SetColumn(grid, MessageSet.ColText, "Text", 480, false);
            SetColumn(grid, MessageSet.ColSecond, "Second language", 360, false);
            SetColumn(grid, MessageSet.ColType, "Message type", 260, true);
            SetColumn(grid, MessageSet.ColNote, "Note", 160, false);
            SetColumn(grid, MessageSet.ColHtml, "HTML", 45, false);
            SetColumn(grid, MessageSet.ColLines, "Max lines", 65, false);
            SetColumn(grid, MessageSet.ColLength, "Max length", 75, false);
            SetColumn(grid, MessageSet.ColState, "State", 170, true);

            grid.Columns[MessageSet.ColTypeRecord].Visible = false;
            grid.Columns[MessageSet.ColSecond].Visible = view.Set.HasSecondLanguage;
            grid.Columns[MessageSet.ColType].ToolTipText = "Double-click or Ctrl+M to edit";
        }

        private static void SetColumn(DataGridView grid, string name, string header, int width, bool readOnly)
        {
            DataGridViewColumn column = grid.Columns[name];
            column.HeaderText = header;
            column.Width = width;
            column.ReadOnly = readOnly;
            column.SortMode = DataGridViewColumnSortMode.Automatic;
        }

        private static void FormatCell(SetView view, DataGridViewCellFormattingEventArgs e)
        {
            if (e.RowIndex < 0)
                return;

            var item = view.Grid.Rows[e.RowIndex].DataBoundItem as DataRowView;
            if (item == null)
                return;

            switch (item.Row[MessageSet.ColState] as string)
            {
                case MessageSet.StateMessageBox: e.CellStyle.BackColor = Color.FromArgb(0xD6, 0xEC, 0xFF); break;
                case MessageSet.StateNoText: e.CellStyle.BackColor = Color.FromArgb(0xFF, 0xD9, 0xEC); break;
                case MessageSet.StateBadType: e.CellStyle.BackColor = Color.FromArgb(0xFF, 0x9C, 0x9C); break;
                case MessageSet.StateTooManyLines:
                case MessageSet.StateTooLong: e.CellStyle.BackColor = Color.FromArgb(0xFF, 0xD8, 0x8A); break;
                case MessageSet.StateNotTranslated: e.CellStyle.BackColor = Color.FromArgb(0xFF, 0xF6, 0xC2); break;
            }
        }

        //////////////////////////////////////////////////////////////////////
        // files

        private void LoadAtStart()
        {
            foreach (SetView view in new[] { m_client, m_server })
            {
                string text = IniFile.Resolve(view.Paths[0].Text);
                if (text != null && File.Exists(text))
                    LoadSet(view, false);
            }

            if (!m_client.Set.Loaded && !m_server.Set.Loaded)
            {
                m_tabs.SelectedIndex = 2;
                m_status.Text = "Choose the language files in the Files tab, or use a language folder.";
            }
        }

        private void LoadSet(SetView view, bool select)
        {
            if (view.Set.Loaded && view.Set.Dirty &&
                MessageBox.Show(this, "Reloading loses the changes of the " + view.Set.Name.ToLowerInvariant() + ". Reload?", "Babidi", MessageBoxButtons.YesNo, MessageBoxIcon.Warning) != DialogResult.Yes)
                return;

            string[] paths = view.Paths.Select(box => IniFile.Resolve(box.Text)).ToArray();
            int logBefore = m_log.Items.Count;
            try
            {
                Cursor = Cursors.WaitCursor;
                view.Set.Load(paths[0], paths[1], paths[2], paths[3]);
            }
            catch (Exception ex)
            {
                AddLog(view.Set.Name, ex.Message + (string.IsNullOrEmpty(paths[0]) ? string.Empty : " (" + paths[0] + ")"));
                MessageBox.Show(this, "Can not load the " + view.Set.Name.ToLowerInvariant() + ":\n" + ex.Message, "Babidi", MessageBoxButtons.OK, MessageBoxIcon.Error);
                return;
            }
            finally
            {
                Cursor = Cursors.Default;
            }

            SaveSettings(view);
            view.Grid.DataSource = new DataView(view.Set.Table) { Sort = MessageSet.ColOrder + " ASC" };
            ApplyFilter();

            if (select)
                m_tabs.SelectedTab = view.Page;

            int notes = m_log.Items.Count - logBefore;
            UpdateTitle();
            UpdateStatus();
            if (notes > 0)
                m_status.Text += string.Format("   ({0} new line(s) in the log)", notes);
        }

        private void SaveActive()
        {
            SetView view = ActiveView;
            if (view == null)
            {
                SaveAll();
                return;
            }

            SaveSet(view);
        }

        private void SaveAll()
        {
            SaveSet(m_client);
            SaveSet(m_server);
        }

        private bool SaveSet(SetView view)
        {
            if (!view.Set.Loaded)
                return true;

            view.Grid.EndEdit();
            try
            {
                view.Set.Save();
                m_status.Text = view.Set.Name + " saved.";
                return true;
            }
            catch (Exception ex)
            {
                AddLog(view.Set.Name, "saving failed: " + ex.Message);
                MessageBox.Show(this, "Can not save the " + view.Set.Name.ToLowerInvariant() + ":\n" + ex.Message, "Babidi", MessageBoxButtons.OK, MessageBoxIcon.Error);
                return false;
            }
        }

        private void BrowseFile(TextBox box, bool alarm)
        {
            using (var dialog = new OpenFileDialog())
            {
                dialog.Filter = alarm ? "Message type files (*.alm)|*.alm|All files (*.*)|*.*" : "Text files (*.dat)|*.dat|All files (*.*)|*.*";
                dialog.CheckFileExists = false;
                string current = IniFile.Resolve(box.Text);
                if (current != null && Directory.Exists(Path.GetDirectoryName(current)))
                    dialog.InitialDirectory = Path.GetDirectoryName(current);

                if (dialog.ShowDialog(this) == DialogResult.OK)
                    box.Text = dialog.FileName;
            }
        }

        private void UseLanguageFolder()
        {
            using (var dialog = new FolderBrowserDialog { Description = "The language folder of the client (it holds local_data.dat)" })
            {
                if (dialog.ShowDialog(this) != DialogResult.OK)
                    return;

                string folder = dialog.SelectedPath;
                m_client.Paths[0].Text = Path.Combine(folder, "local_data.dat");
                m_client.Paths[1].Text = Path.Combine(folder, "local_msg_type.alm");
                m_server.Paths[0].Text = Path.Combine(folder, "local_sync_data.dat");
                m_server.Paths[1].Text = Path.Combine(folder, "local_sync_msg_type.alm");
            }

            LoadSet(m_client, false);
            LoadSet(m_server, false);
            m_tabs.SelectedTab = m_client.Page;
        }

        private void SaveSettings(SetView view)
        {
            for (int i = 0; i < s_pathKeys.Length; ++i)
                IniFile.Write(view.Section, s_pathKeys[i], view.Paths[i].Text);
        }

        private void OnFormClosing(object sender, FormClosingEventArgs e)
        {
            var dirty = new[] { m_client, m_server }.Where(view => view.Set.Loaded && view.Set.Dirty).ToList();
            if (dirty.Count > 0)
            {
                DialogResult answer = MessageBox.Show(this, "Save the changes of the " + string.Join(" and ", dirty.Select(view => view.Set.Name.ToLowerInvariant())) + "?",
                                                      "Babidi", MessageBoxButtons.YesNoCancel, MessageBoxIcon.Question);
                if (answer == DialogResult.Cancel || (answer == DialogResult.Yes && !dirty.All(SaveSet)))
                {
                    e.Cancel = true;
                    return;
                }
            }

            SaveSettings(m_client);
            SaveSettings(m_server);
        }

        //////////////////////////////////////////////////////////////////////
        // editing

        private DataRow GetCurrentRow(SetView view)
        {
            if (view == null || view.Grid.CurrentRow == null)
                return null;

            var item = view.Grid.CurrentRow.DataBoundItem as DataRowView;
            return item != null ? item.Row : null;
        }

        private void EditMessageType()
        {
            SetView view = ActiveView;
            DataRow row = GetCurrentRow(view);
            if (row == null)
                return;

            view.Grid.EndEdit();
            string record = row[MessageSet.ColTypeRecord] as string;
            AlarmRecord alarm = MessageSet.GetAlarm(row);
            if (record != null && alarm == null &&
                MessageBox.Show(this, "The client can not read this message type:\n" + record + "\n\nReplace it?", "Babidi", MessageBoxButtons.YesNo, MessageBoxIcon.Warning) != DialogResult.Yes)
                return;

            if (view.Set.TypePath == null)
            {
                MessageBox.Show(this, "Choose a message type file for the " + view.Set.Name.ToLowerInvariant() + " in the Files tab first.", "Babidi");
                return;
            }

            using (var form = new AlarmForm(row.Field<string>(MessageSet.ColKey), alarm))
            {
                if (form.ShowDialog(this) == DialogResult.OK)
                    MessageSet.SetAlarm(row, form.Result);
            }
        }

        private void AddMessage()
        {
            SetView view = ActiveView;
            if (view == null || !view.Set.Loaded)
                return;

            string key = InputForm.Ask(this, "Add message", "Key of the new message (such as DST_MY_NEW_MESSAGE):");
            if (key == null)
                return;

            key = key.Trim();
            if (key.Length == 0 || key.IndexOfAny(new[] { ' ', '\t', '=', ',', ';', '"' }) >= 0)
            {
                MessageBox.Show(this, "A key can not be empty or hold spaces, '=', ',', ';' or '\"'.", "Babidi");
                return;
            }

            if (view.Set.Table.Rows.Find(key) != null)
            {
                MessageBox.Show(this, key + " already exists.", "Babidi");
                SelectKey(view, key);
                return;
            }

            view.Set.AddMessage(key);
            m_filter.Text = string.Empty;
            SelectKey(view, key);
            UpdateStatus();
        }

        private void RemoveMessage()
        {
            SetView view = ActiveView;
            DataRow row = GetCurrentRow(view);
            if (row == null)
                return;

            string key = row.Field<string>(MessageSet.ColKey);
            if (MessageBox.Show(this, "Remove " + key + " from the text, second language and message type files?", "Babidi", MessageBoxButtons.YesNo, MessageBoxIcon.Question) != DialogResult.Yes)
                return;

            view.Set.RemoveMessage(row);
            UpdateStatus();
        }

        private void SelectKey(SetView view, string key)
        {
            foreach (DataGridViewRow gridRow in view.Grid.Rows)
            {
                var item = gridRow.DataBoundItem as DataRowView;
                if (item != null && (string)item.Row[MessageSet.ColKey] == key)
                {
                    view.Grid.CurrentCell = gridRow.Cells[MessageSet.ColText];
                    return;
                }
            }
        }

        private void OnGridKeyDown(SetView view, KeyEventArgs e)
        {
            if (e.KeyCode == Keys.V && e.Control && !view.Grid.IsCurrentCellInEditMode)
            {
                PasteDown();
                e.Handled = true;
            }
            else if (e.KeyCode == Keys.Enter && view.Grid.CurrentCell != null && view.Grid.Columns[view.Grid.CurrentCell.ColumnIndex].Name == MessageSet.ColType)
            {
                EditMessageType();
                e.Handled = true;
            }
        }

        /// <summary>Pastes the lines of the clipboard into the current column, one row each, from the current row down.</summary>
        private void PasteDown()
        {
            SetView view = ActiveView;
            if (view == null || view.Grid.CurrentCell == null || !Clipboard.ContainsText())
                return;

            DataGridViewColumn column = view.Grid.Columns[view.Grid.CurrentCell.ColumnIndex];
            if (column.ReadOnly || column.ValueType != typeof(string))
            {
                m_status.Text = "This column can not be pasted into.";
                return;
            }

            string[] lines = Clipboard.GetText().Replace("\r\n", "\n").Split('\n');
            int count = lines.Length;
            if (count > 1 && lines[count - 1].Length == 0)
                --count;    // the line break after the last copied cell

            int rowIndex = view.Grid.CurrentCell.RowIndex;
            int pasted = 0;
            for (int i = 0; i < count && rowIndex + i < view.Grid.Rows.Count; ++i, ++pasted)
            {
                var item = (DataRowView)view.Grid.Rows[rowIndex + i].DataBoundItem;
                item.Row[column.DataPropertyName] = lines[i];
            }

            m_status.Text = string.Format("{0} cell(s) pasted.", pasted);
        }

        //////////////////////////////////////////////////////////////////////
        // view

        private void SortActive(bool ascending)
        {
            SetView view = ActiveView;
            if (view == null || view.Grid.CurrentCell == null)
                return;

            DataGridViewColumn column = view.Grid.Columns[view.Grid.CurrentCell.ColumnIndex];
            view.Grid.Sort(column, ascending ? System.ComponentModel.ListSortDirection.Ascending : System.ComponentModel.ListSortDirection.Descending);
        }

        private void SortFileOrder()
        {
            SetView view = ActiveView;
            var data = view != null ? view.Grid.DataSource as DataView : null;
            if (data != null)
                data.Sort = MessageSet.ColOrder + " ASC";
        }

        private void ApplyFilter()
        {
            foreach (SetView view in new[] { m_client, m_server })
            {
                var data = view.Grid.DataSource as DataView;
                if (data == null)
                    continue;

                string text = m_filter.Text.Trim();
                if (text.Length == 0)
                {
                    data.RowFilter = string.Empty;
                    continue;
                }

                string like = "'*" + EscapeLike(text) + "*'";
                var columns = new List<string> { MessageSet.ColKey, MessageSet.ColText, MessageSet.ColType, MessageSet.ColNote, MessageSet.ColState };
                if (view.Set.HasSecondLanguage)
                    columns.Add(MessageSet.ColSecond);

                data.RowFilter = string.Join(" OR ", columns.Select(column => "[" + column + "] LIKE " + like));
            }

            UpdateStatus();
        }

        private static string EscapeLike(string text)
        {
            var builder = new StringBuilder();
            foreach (char c in text)
            {
                if (c == '*' || c == '%' || c == '[' || c == ']')
                    builder.Append('[').Append(c).Append(']');
                else if (c == '\'')
                    builder.Append("''");
                else
                    builder.Append(c);
            }

            return builder.ToString();
        }

        private void ShowFind()
        {
            if (m_find == null || m_find.IsDisposed)
            {
                m_find = new FindForm();
                m_find.FindNext += (s, e) => FindNext();
            }

            m_find.Show(this);
            m_find.Activate();
        }

        /// <summary>Finds the next cell holding the text of the find window, after the current cell.</summary>
        private void FindNext()
        {
            SetView view = ActiveView;
            if (m_find == null || m_find.IsDisposed || string.IsNullOrEmpty(m_find.SearchText))
            {
                ShowFind();
                return;
            }

            if (view == null || view.Grid.Rows.Count == 0)
                return;

            DataGridView grid = view.Grid;
            var columns = grid.Columns.Cast<DataGridViewColumn>().Where(column => column.Visible && column.ValueType == typeof(string)).OrderBy(column => column.DisplayIndex).ToList();
            if (columns.Count == 0)
                return;

            StringComparison comparison = m_find.MatchCase ? StringComparison.Ordinal : StringComparison.OrdinalIgnoreCase;
            int rowCount = grid.Rows.Count;
            int startRow = grid.CurrentCell != null ? grid.CurrentCell.RowIndex : 0;
            int startColumn = grid.CurrentCell != null ? columns.FindIndex(column => column.Index == grid.CurrentCell.ColumnIndex) : -1;

            int total = rowCount * columns.Count;
            int start = startRow * columns.Count + startColumn;
            for (int step = 1; step <= total; ++step)
            {
                int position = (start + step) % total;
                DataGridViewCell cell = grid.Rows[position / columns.Count].Cells[columns[position % columns.Count].Index];
                var value = cell.Value as string;
                if (value != null && value.IndexOf(m_find.SearchText, comparison) >= 0)
                {
                    grid.CurrentCell = cell;
                    m_status.Text = position <= start ? "Found (searched from the top again)." : "Found.";
                    return;
                }
            }

            m_status.Text = "\"" + m_find.SearchText + "\" was not found.";
            System.Media.SystemSounds.Beep.Play();
        }

        //////////////////////////////////////////////////////////////////////
        // state

        private void AddLog(string place, string message)
        {
            var item = new ListViewItem(DateTime.Now.ToLongTimeString());
            item.SubItems.Add(place);
            item.SubItems.Add(message);
            m_log.Items.Add(item);
        }

        private void UpdateTitle()
        {
            bool dirty = (m_client.Set.Loaded && m_client.Set.Dirty) || (m_server.Set.Loaded && m_server.Set.Dirty);
            Text = "Babidi" + (dirty ? " *" : string.Empty);
            m_client.Page.Text = m_client.Set.Name + (m_client.Set.Dirty ? " *" : string.Empty);
            m_server.Page.Text = m_server.Set.Name + (m_server.Set.Dirty ? " *" : string.Empty);
        }

        private void UpdateStatus()
        {
            SetView view = ActiveView;
            if (view == null)
            {
                m_status.Text = string.Format("{0} log line(s).", m_log.Items.Count);
                return;
            }

            if (!view.Set.Loaded)
            {
                m_status.Text = "Not loaded: choose the files in the Files tab.";
                return;
            }

            var data = view.Grid.DataSource as DataView;
            int shown = data != null ? data.Count : 0;
            m_status.Text = string.Format("{0}: {1} message(s), {2} shown.   {3}", view.Set.Name, view.Set.Table.Rows.Count, shown, view.Set.TextPath);
        }
    }
}

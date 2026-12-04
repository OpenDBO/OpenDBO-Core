using System;
using System.Collections.Generic;
using System.Data;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Text;

namespace Babidi
{
    /// <summary>
    /// The messages of one side of the client: the text file (local_data.dat or local_sync_data.dat), its
    /// message types (.alm), optionally the same text in a second language, and Babidi's own notes
    /// (html flag, line and length limits, a note per message).
    /// </summary>
    public sealed class MessageSet
    {
        public const string ColOrder = "Order";
        public const string ColKey = "Key";
        public const string ColText = "Text";
        public const string ColSecond = "Second";
        public const string ColType = "MessageType";
        public const string ColNote = "Note";
        public const string ColHtml = "Html";
        public const string ColLines = "Lines";
        public const string ColLength = "Length";
        public const string ColState = "State";
        public const string ColTypeRecord = "TypeRecord";

        public const string StateMessageBox = "message box";
        public const string StateNoText = "message type without text";
        public const string StateBadType = "bad message type";
        public const string StateTooManyLines = "too many lines";
        public const string StateTooLong = "line too long";
        public const string StateNotTranslated = "not translated";

        private EntryFile m_text;
        private EntryFile m_types;
        private EntryFile m_second;
        private int m_nextOrder;
        private bool m_updating;

        public MessageSet(string name)
        {
            Name = name;
            Table = CreateTable();
        }

        public string Name { get; private set; }
        public DataTable Table { get; private set; }
        public bool Loaded { get; private set; }
        public bool Dirty { get; private set; }
        public bool HasSecondLanguage { get { return m_second != null; } }

        public string TextPath { get { return m_text != null ? m_text.Path : null; } }
        public string TypePath { get { return m_types != null ? m_types.Path : null; } }
        public string SecondPath { get { return m_second != null ? m_second.Path : null; } }
        public string NotesPath { get; private set; }

        public event Action<string, string> Log;
        public event EventHandler DirtyChanged;

        /// <summary>
        /// Loads the files. The text file must exist; the others are optional (a missing message type or notes
        /// file is created on save).
        /// </summary>
        public void Load(string textPath, string typePath, string secondPath, string notesPath)
        {
            if (string.IsNullOrEmpty(textPath) || !File.Exists(textPath))
                throw new FileNotFoundException("The text file does not exist.", textPath);

            DataTable table = CreateTable();
            m_nextOrder = 0;

            m_text = EntryFile.CreateTextFile();
            m_text.Load(textPath, LineFile.Read(textPath, GuessTextEncoding(textPath)), message => WriteLog(textPath, message));
            foreach (string key in m_text.Keys)
                AddRow(table, key).SetField(ColText, m_text.GetValue(key));

            m_second = null;
            if (!string.IsNullOrEmpty(secondPath))
            {
                if (File.Exists(secondPath))
                {
                    m_second = EntryFile.CreateTextFile();
                    m_second.Load(secondPath, LineFile.Read(secondPath, GuessTextEncoding(secondPath)), message => WriteLog(secondPath, message));
                    foreach (string key in m_second.Keys)
                    {
                        DataRow row = table.Rows.Find(key);
                        if (row == null)
                        {
                            row = AddRow(table, key);
                            WriteLog(secondPath, key + " is only in the second language");
                        }

                        row.SetField(ColSecond, m_second.GetValue(key));
                    }
                }
                else
                {
                    WriteLog(secondPath, "the second language file does not exist, the column is not shown");
                }
            }

            m_types = EntryFile.CreateAlarmFile();
            if (!string.IsNullOrEmpty(typePath) && File.Exists(typePath))
            {
                m_types.Load(typePath, LineFile.Read(typePath, LineFile.Latin1), message => WriteLog(typePath, message));
                foreach (string key in m_types.Keys)
                {
                    DataRow row = table.Rows.Find(key);
                    if (row == null)
                        row = AddRow(table, key);

                    string record = m_types.GetValue(key);
                    row.SetField(ColTypeRecord, record);

                    AlarmRecord alarm;
                    if (!AlarmRecord.TryParse(record, out alarm))
                        WriteLog(typePath, key + " has a message type the client can not read: " + record);
                }
            }
            else
            {
                m_types.Load(typePath, LineFile.CreateAnsi(), null);
                if (!string.IsNullOrEmpty(typePath))
                    WriteLog(typePath, "the message type file does not exist, it is created on save");
            }

            NotesPath = notesPath;
            if (!string.IsNullOrEmpty(notesPath) && File.Exists(notesPath))
                LoadNotes(table, notesPath);

            foreach (DataRow row in table.Rows)
                UpdateRow(row);

            table.AcceptChanges();
            table.ColumnChanged += OnColumnChanged;
            table.RowDeleted += (sender, e) => SetDirty(true);

            Table = table;
            Loaded = true;
            SetDirty(false);
        }

        /// <summary>Writes every file of the set.</summary>
        public void Save()
        {
            if (!Loaded)
                return;

            List<string> newKeys = Table.AsEnumerable().OrderBy(row => row.Field<int>(ColOrder)).Select(row => row.Field<string>(ColKey)).ToList();

            m_text.Save(m_text.Path, key => GetValue(key, ColText), newKeys);

            if (m_second != null)
                m_second.Save(m_second.Path, key => GetValue(key, ColSecond), newKeys);

            if (!string.IsNullOrEmpty(m_types.Path))
                m_types.Save(m_types.Path, key => GetValue(key, ColTypeRecord), newKeys);

            if (!string.IsNullOrEmpty(NotesPath))
                SaveNotes(NotesPath);

            Table.AcceptChanges();
            SetDirty(false);
        }

        /// <summary>Adds a message; it is written at the end of the files.</summary>
        public DataRow AddMessage(string key)
        {
            DataRow row = AddRow(Table, key);
            row.SetField(ColText, string.Empty);
            UpdateRow(row);
            SetDirty(true);
            return row;
        }

        public void RemoveMessage(DataRow row)
        {
            Table.Rows.Remove(row);
            SetDirty(true);
        }

        public static AlarmRecord GetAlarm(DataRow row)
        {
            AlarmRecord record;
            return AlarmRecord.TryParse(row[ColTypeRecord] as string, out record) ? record : null;
        }

        public static void SetAlarm(DataRow row, AlarmRecord record)
        {
            row[ColTypeRecord] = record != null ? (object)record.ToString() : DBNull.Value;
        }

        private string GetValue(string key, string column)
        {
            DataRow row = Table.Rows.Find(key);
            return row != null ? row[column] as string : null;
        }

        private void OnColumnChanged(object sender, DataColumnChangeEventArgs e)
        {
            if (m_updating || e.Column.ColumnName == ColState || e.Column.ColumnName == ColType)
                return;

            UpdateRow(e.Row);
            SetDirty(true);
        }

        /// <summary>Fills the readable message type and the state of a row.</summary>
        private void UpdateRow(DataRow row)
        {
            m_updating = true;
            try
            {
                string record = row[ColTypeRecord] as string;
                AlarmRecord alarm = null;
                if (record != null && !AlarmRecord.TryParse(record, out alarm))
                    row[ColType] = "? " + record;
                else
                    row[ColType] = alarm != null ? (object)alarm.Describe() : DBNull.Value;

                row[ColState] = GetState(row, record, alarm);
            }
            finally
            {
                m_updating = false;
            }
        }

        private string GetState(DataRow row, string record, AlarmRecord alarm)
        {
            string text = row[ColText] as string;
            if (record != null && alarm == null)
                return StateBadType;

            if (text == null && record != null)
                return StateNoText;

            object lines = row[ColLines];
            object length = row[ColLength];
            if (lines != DBNull.Value || length != DBNull.Value)
            {
                bool html = row[ColHtml] is bool && (bool)row[ColHtml];
                foreach (string value in new[] { text, row[ColSecond] as string })
                {
                    if (string.IsNullOrEmpty(value))
                        continue;

                    string[] split = value.Split(new[] { html ? "[br]" : "\\n" }, StringSplitOptions.None);
                    if (lines != DBNull.Value && split.Length > (int)lines)
                        return StateTooManyLines;

                    if (length != DBNull.Value && split.Any(line => line.Length > (int)length))
                        return StateTooLong;
                }
            }

            if (m_second != null && !string.IsNullOrEmpty(text) && string.IsNullOrEmpty(row[ColSecond] as string))
                return StateNotTranslated;

            if (alarm != null && alarm.IsMessageBox)
                return StateMessageBox;

            return string.Empty;
        }

        /// <summary>
        /// Babidi's notes: for each message a "KEY=html,lines,length" line, then the note on the next line
        /// (the user data file of the original Babidi).
        /// </summary>
        private void LoadNotes(DataTable table, string path)
        {
            LineFile file = LineFile.Read(path, new UnicodeEncoding(false, false));
            for (int i = 0; i < file.Lines.Count; ++i)
            {
                string line = file.Lines[i].Trim();
                int equal = line.IndexOf('=');
                if (equal <= 0)
                    continue;

                string key = line.Substring(0, equal).Trim();
                string[] values = line.Substring(equal + 1).Split(',');
                string note = i + 1 < file.Lines.Count ? file.Lines[i + 1] : string.Empty;
                ++i;

                DataRow row = table.Rows.Find(key);
                if (row == null)
                {
                    WriteLog(path, key + " has a note but no message");
                    continue;
                }

                int number;
                if (values.Length > 0 && values[0].Trim().Length > 0)
                    row[ColHtml] = values[0].Trim() == "1";
                if (values.Length > 1 && int.TryParse(values[1].Trim(), NumberStyles.None, CultureInfo.InvariantCulture, out number))
                    row[ColLines] = number;
                if (values.Length > 2 && int.TryParse(values[2].Trim(), NumberStyles.None, CultureInfo.InvariantCulture, out number))
                    row[ColLength] = number;
                if (note.Length > 0)
                    row[ColNote] = note;
            }
        }

        private void SaveNotes(string path)
        {
            var lines = new List<string>();
            foreach (DataRow row in Table.AsEnumerable().OrderBy(r => r.Field<int>(ColOrder)))
            {
                bool html = row[ColHtml] is bool && (bool)row[ColHtml];
                object maxLines = row[ColLines];
                object maxLength = row[ColLength];
                string note = row[ColNote] as string;
                if (!html && maxLines == DBNull.Value && maxLength == DBNull.Value && string.IsNullOrEmpty(note))
                    continue;

                lines.Add(string.Format(CultureInfo.InvariantCulture, "{0}={1},{2},{3}", row[ColKey], html ? 1 : 0, maxLines, maxLength));
                lines.Add((note ?? string.Empty).Replace("\r", " ").Replace("\n", " "));
            }

            LineFile.CreateUnicode().Write(path, lines);
        }

        private DataRow AddRow(DataTable table, string key)
        {
            DataRow row = table.NewRow();
            row[ColOrder] = m_nextOrder++;
            row[ColKey] = key;
            table.Rows.Add(row);
            return row;
        }

        private static Encoding GuessTextEncoding(string path)
        {
            // the client's text files are UTF-16; without a byte order mark, zero bytes tell UTF-16 from 8-bit text
            byte[] head = new byte[512];
            int read;
            using (var stream = File.OpenRead(path))
                read = stream.Read(head, 0, head.Length);

            for (int i = 1; i < read; i += 2)
            {
                if (head[i] == 0)
                    return new UnicodeEncoding(false, false);
            }

            return new UTF8Encoding(false);
        }

        private static DataTable CreateTable()
        {
            var table = new DataTable("Messages") { Locale = CultureInfo.InvariantCulture };
            table.Columns.Add(ColOrder, typeof(int));
            table.Columns.Add(ColKey, typeof(string));
            table.Columns.Add(ColText, typeof(string));
            table.Columns.Add(ColSecond, typeof(string));
            table.Columns.Add(ColType, typeof(string));
            table.Columns.Add(ColNote, typeof(string));
            table.Columns.Add(ColHtml, typeof(bool)).DefaultValue = false;
            table.Columns.Add(ColLines, typeof(int));
            table.Columns.Add(ColLength, typeof(int));
            table.Columns.Add(ColState, typeof(string));
            table.Columns.Add(ColTypeRecord, typeof(string));
            table.PrimaryKey = new[] { table.Columns[ColKey] };
            return table;
        }

        private void SetDirty(bool dirty)
        {
            if (Dirty == dirty)
                return;

            Dirty = dirty;
            if (DirtyChanged != null)
                DirtyChanged(this, EventArgs.Empty);
        }

        private void WriteLog(string place, string message)
        {
            if (Log != null)
                Log(Path.GetFileName(place ?? Name), message);
        }
    }
}

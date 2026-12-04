using System;
using System.Collections.Generic;
using System.Text;
using System.Text.RegularExpressions;

namespace Babidi
{
    /// <summary>
    /// A file of "key, separator, value" lines (local_data.dat or a .alm file), read so that saving writes
    /// untouched lines back as they were: comments, blank lines and unknown lines stay, an edited entry keeps
    /// its spacing, and a new entry is added at the end.
    /// </summary>
    public sealed class EntryFile
    {
        private sealed class Entry
        {
            public int Line;            // the first line of the key
            public string Prefix;       // the spacing before the key, and the separator after it
            public string Separator;
            public string Suffix;
            public string FirstValue;   // the value on that line
            public string Value;        // the value the client uses: the last line of the key wins
            public bool Duplicated;
        }

        private readonly Regex m_pattern;
        private readonly string m_open;
        private readonly string m_close;
        private readonly string m_newSeparator;
        private readonly Dictionary<string, Entry> m_entries = new Dictionary<string, Entry>(StringComparer.Ordinal);
        private readonly List<string> m_keys = new List<string>();
        private readonly HashSet<int> m_duplicateLines = new HashSet<int>();
        private string[] m_keyOfLine = new string[0];

        public LineFile File { get; private set; }
        public string Path { get; private set; }

        private EntryFile(Regex pattern, string open, string close, string newSeparator)
        {
            m_pattern = pattern;
            m_open = open;
            m_close = close;
            m_newSeparator = newSeparator;
        }

        /// <summary>KEY="text" lines, as CDisplayParser reads them.</summary>
        public static EntryFile CreateTextFile()
        {
            var pattern = new Regex("^(?<pre>\\s*)(?<key>[^\\s=]+)(?<sep>\\s*=\\s*)\"(?<value>.*)\"(?<post>\\s*)$", RegexOptions.Compiled);
            return new EntryFile(pattern, "\"", "\"", "=");
        }

        /// <summary>KEY,record; lines, as CAlarmManager::ParseData reads them.</summary>
        public static EntryFile CreateAlarmFile()
        {
            var pattern = new Regex("^(?<pre>\\s*)(?<key>[^\\s,;]+)(?<sep>\\s*,)(?<value>.*);(?<post>\\s*)$", RegexOptions.Compiled);
            return new EntryFile(pattern, string.Empty, ";", ",");
        }

        /// <summary>The keys in the order of their first line.</summary>
        public IList<string> Keys
        {
            get { return m_keys; }
        }

        public string GetValue(string key)
        {
            Entry entry;
            return m_entries.TryGetValue(key, out entry) ? entry.Value : null;
        }

        /// <summary>Reads the file. Lines it does not understand and duplicated keys are reported to <paramref name="log"/>.</summary>
        public void Load(string path, LineFile file, Action<string> log)
        {
            Path = path;
            File = file;
            Parse(log);
        }

        /// <summary>
        /// Writes the file. <paramref name="valueOf"/> gives the current value of a key, or null to drop it;
        /// <paramref name="newKeys"/> are added at the end when they have a value.
        /// </summary>
        public void Save(string path, Func<string, string> valueOf, IEnumerable<string> newKeys)
        {
            var lines = new List<string>(File.Lines.Count);
            for (int i = 0; i < File.Lines.Count; ++i)
            {
                if (m_duplicateLines.Contains(i))
                    continue;   // the value of the key is written on its first line

                string key = m_keyOfLine[i];
                if (key == null)
                {
                    lines.Add(File.Lines[i]);
                    continue;
                }

                string value = valueOf(key);
                if (value == null)
                    continue;

                Entry entry = m_entries[key];
                if (!entry.Duplicated && string.Equals(value, entry.FirstValue, StringComparison.Ordinal))
                    lines.Add(File.Lines[i]);
                else
                    lines.Add(entry.Prefix + key + entry.Separator + m_open + value + m_close + entry.Suffix);
            }

            foreach (string key in newKeys)
            {
                if (m_entries.ContainsKey(key))
                    continue;

                string value = valueOf(key);
                if (value != null)
                    lines.Add(key + m_newSeparator + m_open + value + m_close);
            }

            File.Write(path, lines);
            Path = path;
            Parse(null);
        }

        private void Parse(Action<string> log)
        {
            m_entries.Clear();
            m_keys.Clear();
            m_duplicateLines.Clear();
            m_keyOfLine = new string[File.Lines.Count];

            for (int i = 0; i < File.Lines.Count; ++i)
            {
                string line = File.Lines[i];
                Match match = m_pattern.Match(line);
                if (!match.Success)
                {
                    string trimmed = line.Trim();
                    if (log != null && trimmed.Length > 0 && !trimmed.StartsWith("//", StringComparison.Ordinal))
                        log(string.Format("line {0} is not an entry, it is kept as it is: {1}", i + 1, Shorten(trimmed)));
                    continue;
                }

                string key = match.Groups["key"].Value;
                string value = match.Groups["value"].Value;

                Entry entry;
                if (m_entries.TryGetValue(key, out entry))
                {
                    if (log != null)
                        log(string.Format("{0} is on line {1} and again on line {2}; the client uses the last one, saving keeps only that value", key, entry.Line + 1, i + 1));

                    entry.Value = value;
                    entry.Duplicated = true;
                    m_duplicateLines.Add(i);
                    continue;
                }

                entry = new Entry
                {
                    Line = i,
                    Prefix = match.Groups["pre"].Value,
                    Separator = match.Groups["sep"].Value,
                    Suffix = match.Groups["post"].Value,
                    FirstValue = value,
                    Value = value,
                };

                m_entries.Add(key, entry);
                m_keys.Add(key);
                m_keyOfLine[i] = key;
            }
        }

        private static string Shorten(string text)
        {
            return text.Length > 80 ? text.Substring(0, 80) + "..." : text;
        }
    }
}

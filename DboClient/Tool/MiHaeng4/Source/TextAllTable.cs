using System;
using System.Collections.Generic;
using System.IO;
using System.Text;

namespace MiHaeng4
{
    /// <summary>A kind of name the quest text can point at with a [tag = "id"] tag, and the text table it lives in.</summary>
    public sealed class TagKind
    {
        private TagKind(string tag, int table)
        {
            Tag = tag;
            Table = table;
        }

        /// <summary>The tag as the quest text writes it (Logic_CallbackHtmlUserTag compares it lower case).</summary>
        public string Tag { get; private set; }

        /// <summary>The table of table_text_all_data.rdf (CTextAllTable::TABLETYPE).</summary>
        public int Table { get; private set; }

        /// <summary>In the order a name is looked up when the same name is in several tables.</summary>
        public static readonly TagKind[] All =
        {
            new TagKind("npc", 6), new TagKind("mob", 5), new TagKind("object", 11), new TagKind("place", 10),
            new TagKind("item", 3), new TagKind("questItem", 12), new TagKind("skill", 7), new TagKind("etc", 13),
        };
    }

    /// <summary>
    /// table_text_all_data.rdf: for each table a type and a payload length, then a margin byte and
    /// (tblidx, character count, UTF-16 text) records (CTextAllTable::LoadFromBinary).
    /// </summary>
    public sealed class TextAllTable
    {
        public struct Name
        {
            public TagKind Kind;
            public uint Id;
        }

        private readonly Dictionary<int, Dictionary<uint, string>> m_tables = new Dictionary<int, Dictionary<uint, string>>();
        private readonly Dictionary<string, Name> m_names = new Dictionary<string, Name>(StringComparer.Ordinal);

        public string Path { get; private set; }

        /// <summary>The number of names a [name] tag can be turned into.</summary>
        public int NameCount
        {
            get { return m_names.Count; }
        }

        public static TextAllTable Load(string path)
        {
            var table = new TextAllTable { Path = path };
            byte[] data = File.ReadAllBytes(path);
            int position = 0;
            while (position < data.Length)
            {
                if (data.Length - position < 8)
                    throw new InvalidDataException(string.Format("{0}: the file ends inside a table header at byte {1}.", System.IO.Path.GetFileName(path), position));

                int type = BitConverter.ToInt32(data, position);
                int length = BitConverter.ToInt32(data, position + 4);
                position += 8;
                if (length < 0 || length > data.Length - position)
                    throw new InvalidDataException(string.Format("{0}: table {1} is longer than the file.", System.IO.Path.GetFileName(path), type));

                Dictionary<uint, string> texts;
                if (!table.m_tables.TryGetValue(type, out texts))
                {
                    texts = new Dictionary<uint, string>();
                    table.m_tables.Add(type, texts);
                }

                ReadTexts(data, position + 1, position + length, texts);    // + 1: the margin byte
                position += length;
            }

            table.IndexNames();
            return table;
        }

        private static void ReadTexts(byte[] data, int position, int end, Dictionary<uint, string> texts)
        {
            while (end - position >= 6)
            {
                uint id = BitConverter.ToUInt32(data, position);
                int count = BitConverter.ToUInt16(data, position + 4);
                position += 6;
                if (count * 2 > end - position)
                    throw new InvalidDataException("A text is longer than its table.");

                string text = Encoding.Unicode.GetString(data, position, count * 2);
                position += count * 2;
                if (!texts.ContainsKey(id))
                    texts.Add(id, text);
            }
        }

        private void IndexNames()
        {
            foreach (TagKind kind in TagKind.All)
            {
                Dictionary<uint, string> texts;
                if (!m_tables.TryGetValue(kind.Table, out texts))
                    continue;

                foreach (KeyValuePair<uint, string> text in texts)
                {
                    if (text.Value.Length > 0 && !m_names.ContainsKey(text.Value))
                        m_names.Add(text.Value, new Name { Kind = kind, Id = text.Key });
                }
            }
        }

        public string GetText(int table, uint id)
        {
            Dictionary<uint, string> texts;
            string text;
            return m_tables.TryGetValue(table, out texts) && texts.TryGetValue(id, out text) ? text : null;
        }

        /// <summary>The npc, mob, object, place, item, quest item, skill or etc text with this exact name.</summary>
        public bool TryFindName(string name, out Name found)
        {
            return m_names.TryGetValue(name, out found);
        }
    }
}

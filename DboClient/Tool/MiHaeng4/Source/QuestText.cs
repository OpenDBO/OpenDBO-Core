using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Text;
using System.Xml;
using System.Xml.Linq;

namespace MiHaeng4
{
    /// <summary>One text of the quest text table.</summary>
    public sealed class QuestText
    {
        public QuestText(string id, string text)
        {
            Id = id;
            Text = text;
        }

        public string Id { get; private set; }
        public string Text { get; set; }
    }

    /// <summary>
    /// The quest text XML: &lt;dataroot&gt;&lt;Table_Data_KOR&gt;&lt;F1&gt;id&lt;/F1&gt;&lt;F2&gt;text&lt;/F2&gt;&lt;/Table_Data_KOR&gt;...,
    /// the first row naming the columns (CTextTable::InitializeFromXmlDoc reads /dataroot/*/F1 and F2).
    /// </summary>
    public static class QuestTextXml
    {
        private const string RowName = "Table_Data_KOR";
        private const string IdHeader = "Quest_Text_Index";
        private const string TextHeader = "Quest_Text";

        public static void Write(string path, IEnumerable<QuestText> texts)
        {
            var settings = new XmlWriterSettings
            {
                Encoding = new UTF8Encoding(true),
                Indent = true,
                NewLineHandling = NewLineHandling.Entitize,     // a line break in a text stays as it is
            };

            string temp = path + ".tmp";
            using (XmlWriter writer = XmlWriter.Create(temp, settings))
            {
                writer.WriteStartElement("dataroot");
                WriteRow(writer, IdHeader, TextHeader);
                foreach (QuestText text in texts)
                    WriteRow(writer, text.Id, text.Text);
                writer.WriteEndElement();
            }

            Replace(temp, path);
        }

        private static void WriteRow(XmlWriter writer, string id, string text)
        {
            writer.WriteStartElement(RowName);
            writer.WriteElementString("F1", id);
            writer.WriteElementString("F2", text);
            writer.WriteEndElement();
        }

        /// <summary>Reads the rows of a quest text XML. A first row without a number id is the column names.</summary>
        public static List<QuestText> Read(string path)
        {
            XDocument document = XDocument.Load(path, LoadOptions.PreserveWhitespace | LoadOptions.SetLineInfo);
            var texts = new List<QuestText>();
            if (document.Root == null)
                return texts;

            bool first = true;
            foreach (XElement row in document.Root.Elements())
            {
                XElement id = row.Element("F1");
                XElement text = row.Element("F2");
                if (id == null && text == null)
                    continue;

                string idValue = id != null ? id.Value.Trim() : string.Empty;
                uint number;
                if (!uint.TryParse(idValue, NumberStyles.None, CultureInfo.InvariantCulture, out number))
                {
                    if (first)
                    {
                        first = false;
                        continue;   // the column names
                    }

                    throw new InvalidDataException(string.Format("{0} line {1}: the id \"{2}\" is not a number.", System.IO.Path.GetFileName(path), ((IXmlLineInfo)row).LineNumber, idValue));
                }

                first = false;
                texts.Add(new QuestText(idValue, text != null ? text.Value : string.Empty));
            }

            return texts;
        }

        internal static void Replace(string temp, string path)
        {
            if (File.Exists(path))
                File.Delete(path);
            File.Move(temp, path);
        }
    }

    /// <summary>
    /// table_quest_text_data.rdf: a margin byte, then (tblidx, character count, UTF-16 text) records
    /// (CQuestTextDataTable::LoadFromBinary). The client keeps the first record of an id.
    /// </summary>
    public static class QuestTextRdf
    {
        private const byte Margin = 1;

        public static List<QuestText> Read(string path)
        {
            byte[] data = File.ReadAllBytes(path);
            var texts = new List<QuestText>();
            int position = 1;
            while (data.Length - position >= 6)
            {
                uint id = BitConverter.ToUInt32(data, position);
                int count = BitConverter.ToUInt16(data, position + 4);
                position += 6;
                if (count * 2 > data.Length - position)
                    throw new InvalidDataException(string.Format("{0}: the text of {1} is longer than the file.", Path.GetFileName(path), id));

                texts.Add(new QuestText(id.ToString(CultureInfo.InvariantCulture), Encoding.Unicode.GetString(data, position, count * 2)));
                position += count * 2;
            }

            if (position != data.Length)
                throw new InvalidDataException(string.Format("{0}: {1} byte(s) at the end are not a text.", Path.GetFileName(path), data.Length - position));

            return texts;
        }

        /// <summary>Writes the texts in their order. Ids that are not numbers or texts too long for the file stop the writing.</summary>
        public static void Write(string path, IEnumerable<QuestText> texts)
        {
            string temp = path + ".tmp";
            try
            {
                using (var writer = new BinaryWriter(File.Create(temp)))
                {
                    writer.Write(Margin);
                    foreach (QuestText text in texts)
                    {
                        uint id;
                        if (!uint.TryParse(text.Id, NumberStyles.None, CultureInfo.InvariantCulture, out id))
                            throw new InvalidDataException(string.Format("The id \"{0}\" is not a number.", text.Id));

                        string value = text.Text ?? string.Empty;
                        if (value.Length > ushort.MaxValue)
                            throw new InvalidDataException(string.Format("The text of {0} is longer than {1} characters.", text.Id, ushort.MaxValue));

                        writer.Write(id);
                        writer.Write((ushort)value.Length);
                        writer.Write(Encoding.Unicode.GetBytes(value));
                    }
                }
            }
            catch
            {
                File.Delete(temp);
                throw;
            }

            QuestTextXml.Replace(temp, path);
        }

        /// <summary>The ids that appear more than once (the client only keeps their first text).</summary>
        public static List<string> FindDuplicates(IEnumerable<QuestText> texts)
        {
            return texts.GroupBy(text => text.Id, StringComparer.Ordinal).Where(group => group.Count() > 1).Select(group => group.Key).ToList();
        }
    }

    /// <summary>Turns [name] tags of quest text into [npc = "id"] tags, or into the names of another language.</summary>
    public sealed class TagConverter
    {
        private static readonly HashSet<string> s_keep = new HashSet<string>(StringComparer.OrdinalIgnoreCase) { "user", "class", "race", "br" };

        private readonly TextAllTable m_names;
        private readonly TextAllTable m_target;

        /// <param name="names">Where the names of the tags are looked up.</param>
        /// <param name="target">null to write ids, or the table of the language the names are turned into.</param>
        public TagConverter(TextAllTable names, TextAllTable target)
        {
            m_names = names;
            m_target = target;
            Missing = new SortedSet<string>(StringComparer.Ordinal);
        }

        /// <summary>The tags that looked like names but were not found.</summary>
        public SortedSet<string> Missing { get; private set; }

        public int Converted { get; private set; }

        public string Convert(string text)
        {
            if (string.IsNullOrEmpty(text) || text.IndexOf('[') < 0)
                return text;

            var builder = new StringBuilder(text.Length + 16);
            int position = 0;
            while (position < text.Length)
            {
                int open = text.IndexOf('[', position);
                int close = open >= 0 ? text.IndexOf(']', open + 1) : -1;
                if (open < 0 || close < 0)
                {
                    builder.Append(text, position, text.Length - position);
                    break;
                }

                int nested = text.IndexOf('[', open + 1, close - open - 1);
                if (nested >= 0)
                {
                    builder.Append(text, position, nested - position);
                    position = nested;
                    continue;
                }

                builder.Append(text, position, open - position);
                string inside = text.Substring(open + 1, close - open - 1);
                builder.Append('[').Append(ConvertTag(inside)).Append(']');
                position = close + 1;
            }

            return builder.ToString();
        }

        private string ConvertTag(string inside)
        {
            // [user], [br] and tags with a value ([npc = "1"], [metatag = 5], [font ...]) are not names
            if (inside.Length == 0 || s_keep.Contains(inside) || inside.IndexOf('=') >= 0 || inside.StartsWith("/", StringComparison.Ordinal))
                return inside;

            TextAllTable.Name name;
            if (!m_names.TryFindName(inside, out name))
            {
                Missing.Add(inside);
                return inside;
            }

            if (m_target == null)
            {
                ++Converted;
                return string.Format(CultureInfo.InvariantCulture, "{0} = \"{1}\"", name.Kind.Tag, name.Id);
            }

            string translated = m_target.GetText(name.Kind.Table, name.Id);
            if (string.IsNullOrEmpty(translated))
            {
                Missing.Add(inside);
                return inside;
            }

            ++Converted;
            return translated;
        }
    }
}

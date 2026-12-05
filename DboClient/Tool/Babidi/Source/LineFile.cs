using System;
using System.Collections.Generic;
using System.IO;
using System.Text;

namespace Babidi
{
    /// <summary>
    /// A text file kept as its lines, with the encoding, byte order mark, line break and final line break it had,
    /// so writing it back unchanged gives the same bytes.
    /// </summary>
    public sealed class LineFile
    {
        public readonly List<string> Lines = new List<string>();

        public Encoding Encoding { get; private set; }
        public bool HasByteOrderMark { get; private set; }
        public string NewLine { get; private set; }
        public bool EndsWithNewLine { get; private set; }

        private LineFile(Encoding encoding, bool hasByteOrderMark, string newLine, bool endsWithNewLine)
        {
            Encoding = encoding;
            HasByteOrderMark = hasByteOrderMark;
            NewLine = newLine;
            EndsWithNewLine = endsWithNewLine;
        }

        /// <summary>The UTF-16 text files of the client (local_data.dat): byte order mark and CRLF.</summary>
        public static LineFile CreateUnicode()
        {
            return new LineFile(new UnicodeEncoding(false, false), true, "\r\n", true);
        }

        /// <summary>The 8-bit message type files of the client (.alm): no byte order mark and LF.</summary>
        public static LineFile CreateAnsi()
        {
            return new LineFile(Latin1, false, "\n", false);
        }

        /// <summary>Bytes 0-255 map to the same characters, so any 8-bit file reads and writes back unchanged.</summary>
        public static Encoding Latin1
        {
            get { return Encoding.GetEncoding(28591); }
        }

        /// <summary>Reads a file; without a byte order mark, <paramref name="fallback"/> decides the encoding.</summary>
        public static LineFile Read(string path, Encoding fallback)
        {
            byte[] bytes = File.ReadAllBytes(path);

            Encoding encoding = fallback;
            int skip = 0;
            bool bom = false;
            if (bytes.Length >= 2 && bytes[0] == 0xFF && bytes[1] == 0xFE)
            {
                encoding = new UnicodeEncoding(false, false);
                skip = 2;
                bom = true;
            }
            else if (bytes.Length >= 3 && bytes[0] == 0xEF && bytes[1] == 0xBB && bytes[2] == 0xBF)
            {
                encoding = new UTF8Encoding(false);
                skip = 3;
                bom = true;
            }

            string text = encoding.GetString(bytes, skip, bytes.Length - skip);

            string newLine = text.Contains("\r\n") ? "\r\n" : (text.Contains("\n") ? "\n" : (fallback is UnicodeEncoding ? "\r\n" : "\n"));
            bool endsWithNewLine = text.EndsWith(newLine, StringComparison.Ordinal);
            if (endsWithNewLine)
                text = text.Substring(0, text.Length - newLine.Length);

            var file = new LineFile(encoding, bom, newLine, endsWithNewLine);
            if (text.Length > 0 || endsWithNewLine)
                file.Lines.AddRange(text.Split(new[] { newLine }, StringSplitOptions.None));

            return file;
        }

        /// <summary>Writes the lines, replacing the file only once all of it is written.</summary>
        public void Write(string path, IList<string> lines)
        {
            var builder = new StringBuilder();
            for (int i = 0; i < lines.Count; ++i)
            {
                if (i > 0)
                    builder.Append(NewLine);
                builder.Append(lines[i]);
            }

            if (EndsWithNewLine && lines.Count > 0)
                builder.Append(NewLine);

            byte[] body = Encoding.GetBytes(builder.ToString());
            byte[] preamble = new byte[0];
            if (HasByteOrderMark)
                preamble = Encoding is UnicodeEncoding ? new byte[] { 0xFF, 0xFE } : new byte[] { 0xEF, 0xBB, 0xBF };

            string folder = Path.GetDirectoryName(Path.GetFullPath(path));
            if (!string.IsNullOrEmpty(folder))
                Directory.CreateDirectory(folder);

            string temp = path + ".tmp";
            using (var stream = new FileStream(temp, FileMode.Create, FileAccess.Write))
            {
                stream.Write(preamble, 0, preamble.Length);
                stream.Write(body, 0, body.Length);
            }

            if (File.Exists(path))
                File.Replace(temp, path, null);
            else
                File.Move(temp, path);

            Lines.Clear();
            Lines.AddRange(lines);
        }
    }
}

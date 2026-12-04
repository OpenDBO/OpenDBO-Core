using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Runtime.InteropServices;
using System.Text;
using System.Windows.Forms;

namespace MiHaeng4
{
    /// <summary>Reads and writes MiHaeng4.ini, next to the program.</summary>
    public static class IniFile
    {
        private const string FileName = "MiHaeng4.ini";

        [DllImport("kernel32.dll", CharSet = CharSet.Unicode)]
        private static extern int GetPrivateProfileString(string section, string key, string defaultValue, StringBuilder value, int size, string path);

        [DllImport("kernel32.dll", CharSet = CharSet.Unicode)]
        [return: MarshalAs(UnmanagedType.Bool)]
        private static extern bool WritePrivateProfileString(string section, string key, string value, string path);

        private static string FullPath
        {
            get { return Path.Combine(Application.StartupPath, FileName); }
        }

        public static string Read(string section, string key, string defaultValue)
        {
            var value = new StringBuilder(1024);
            GetPrivateProfileString(section, key, defaultValue, value, value.Capacity, FullPath);
            return value.ToString();
        }

        public static void Write(string section, string key, string value)
        {
            WritePrivateProfileString(section, key, value ?? string.Empty, FullPath);
        }

        public static List<string> ReadList(string section)
        {
            var list = new List<string>();
            int count;
            int.TryParse(Read(section, "COUNT", "0"), NumberStyles.None, CultureInfo.InvariantCulture, out count);
            for (int i = 0; i < count; ++i)
            {
                string value = Read(section, "FILE" + i.ToString(CultureInfo.InvariantCulture), string.Empty);
                if (value.Length > 0)
                    list.Add(value);
            }

            return list;
        }

        public static void WriteList(string section, IList<string> values)
        {
            WritePrivateProfileString(section, null, null, FullPath);   // drops the old list
            Write(section, "COUNT", values.Count.ToString(CultureInfo.InvariantCulture));
            for (int i = 0; i < values.Count; ++i)
                Write(section, "FILE" + i.ToString(CultureInfo.InvariantCulture), values[i]);
        }

        /// <summary>A path of the settings: relative ones are relative to the program's folder.</summary>
        public static string Resolve(string path)
        {
            if (string.IsNullOrWhiteSpace(path))
                return null;

            return Path.IsPathRooted(path) ? path : Path.GetFullPath(Path.Combine(Application.StartupPath, path));
        }
    }
}

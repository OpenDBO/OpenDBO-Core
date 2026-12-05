using System.IO;
using System.Runtime.InteropServices;
using System.Text;
using System.Windows.Forms;

namespace Babidi
{
    /// <summary>Reads and writes Babidi.ini, next to the program.</summary>
    public static class IniFile
    {
        private const string FileName = "Babidi.ini";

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

        /// <summary>A path of the settings: relative ones are relative to the program's folder.</summary>
        public static string Resolve(string path)
        {
            if (string.IsNullOrWhiteSpace(path))
                return null;

            return Path.IsPathRooted(path) ? path : Path.GetFullPath(Path.Combine(Application.StartupPath, path));
        }
    }
}

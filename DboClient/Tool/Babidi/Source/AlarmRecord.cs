using System;
using System.Collections.Generic;
using System.Globalization;

namespace Babidi
{
    /// <summary>
    /// How the client shows a message (the first field of a message type record, a bit set).
    /// </summary>
    [Flags]
    public enum AlarmFlags : uint
    {
        None = 0,
        MessageBox = 0x01,
        LobbyMessageBox = 0x02,
        ChatWarning = 0x04,
        TimedNotice = 0x08,
        ActionNotice = 0x10,
        ChatNotice = 0x20,
        Log = 0x40,
        Console = 0x80,
    }

    /// <summary>
    /// One message type record of a .alm file, the part between "KEY," and ";":
    /// type, popup, input box, value 5, accept duplicate, value 7, then four buttons of three fields
    /// (shown, text key, tooltip key). This is the layout CAlarmManager::ParseData reads.
    /// </summary>
    public sealed class AlarmRecord
    {
        public const int FieldCount = 18;
        public const int ButtonCount = 4;
        public const string NoButtonText = "NOT_DEFINE";
        public const string NoTooltip = "NO_TOOLTIP";

        private const int FirstButtonField = 6;

        private readonly string[] m_fields;

        private AlarmRecord(string[] fields)
        {
            m_fields = fields;
        }

        /// <summary>A record that only writes the message to the chat.</summary>
        public static AlarmRecord CreateDefault()
        {
            var fields = new List<string> { "4", "0", "0", "0", "0", "0" };
            for (int i = 0; i < ButtonCount; ++i)
            {
                fields.Add("0");
                fields.Add(NoButtonText);
                fields.Add(NoTooltip);
            }

            return new AlarmRecord(fields.ToArray());
        }

        public static bool TryParse(string body, out AlarmRecord record)
        {
            record = null;
            if (body == null)
                return false;

            string[] fields = body.Split(',');
            if (fields.Length != FieldCount)
                return false;

            for (int i = 0; i < fields.Length; ++i)
                fields[i] = fields[i].Trim();

            uint value;
            for (int i = 0; i < FirstButtonField; ++i)
            {
                if (!uint.TryParse(fields[i], NumberStyles.None, CultureInfo.InvariantCulture, out value))
                    return false;
            }

            for (int i = 0; i < ButtonCount; ++i)
            {
                if (!uint.TryParse(fields[FirstButtonField + i * 3], NumberStyles.None, CultureInfo.InvariantCulture, out value))
                    return false;
            }

            record = new AlarmRecord(fields);
            return true;
        }

        public AlarmRecord Clone()
        {
            return new AlarmRecord((string[])m_fields.Clone());
        }

        public AlarmFlags Flags
        {
            get { return (AlarmFlags)GetNumber(0); }
            set { SetNumber(0, (uint)value); }
        }

        public bool Popup
        {
            get { return GetNumber(1) != 0; }
            set { SetNumber(1, value ? 1u : 0u); }
        }

        public bool HasInput
        {
            get { return GetNumber(2) != 0; }
            set { SetNumber(2, value ? 1u : 0u); }
        }

        /// <summary>Read by the client but not used.</summary>
        public uint Value5
        {
            get { return GetNumber(3); }
            set { SetNumber(3, value); }
        }

        public bool AcceptDuplicate
        {
            get { return GetNumber(4) != 0; }
            set { SetNumber(4, value ? 1u : 0u); }
        }

        /// <summary>Read by the client but not used.</summary>
        public uint Value7
        {
            get { return GetNumber(5); }
            set { SetNumber(5, value); }
        }

        public bool IsMessageBox
        {
            get { return (Flags & (AlarmFlags.MessageBox | AlarmFlags.LobbyMessageBox)) != 0; }
        }

        public bool GetButtonShown(int button)
        {
            return GetNumber(FirstButtonField + button * 3) != 0;
        }

        public void SetButtonShown(int button, bool shown)
        {
            SetNumber(FirstButtonField + button * 3, shown ? 1u : 0u);
        }

        public string GetButtonText(int button)
        {
            return m_fields[FirstButtonField + button * 3 + 1];
        }

        public void SetButtonText(int button, string key)
        {
            m_fields[FirstButtonField + button * 3 + 1] = CleanToken(key, NoButtonText);
        }

        public string GetButtonTooltip(int button)
        {
            return m_fields[FirstButtonField + button * 3 + 2];
        }

        public void SetButtonTooltip(int button, string key)
        {
            m_fields[FirstButtonField + button * 3 + 2] = CleanToken(key, NoTooltip);
        }

        /// <summary>The record as written in the file, without the key.</summary>
        public override string ToString()
        {
            return string.Join(",", m_fields);
        }

        /// <summary>A short readable summary for the grid.</summary>
        public string Describe()
        {
            var parts = new List<string>();
            AlarmFlags flags = Flags;
            if ((flags & AlarmFlags.MessageBox) != 0) parts.Add("message box");
            if ((flags & AlarmFlags.LobbyMessageBox) != 0) parts.Add("lobby message box");
            if ((flags & AlarmFlags.ChatWarning) != 0) parts.Add("chat warning");
            if ((flags & AlarmFlags.TimedNotice) != 0) parts.Add("timed notice");
            if ((flags & AlarmFlags.ActionNotice) != 0) parts.Add("action notice");
            if ((flags & AlarmFlags.ChatNotice) != 0) parts.Add("chat notice");
            if ((flags & AlarmFlags.Log) != 0) parts.Add("log");
            if ((flags & AlarmFlags.Console) != 0) parts.Add("console");

            string text = string.Format(CultureInfo.InvariantCulture, "{0}: {1}", (uint)flags, parts.Count > 0 ? string.Join(" + ", parts) : "none");

            if (IsMessageBox)
            {
                if (Popup) text += ", popup";
                if (HasInput) text += ", input";

                var buttons = new List<string>();
                for (int i = 0; i < ButtonCount; ++i)
                {
                    if (GetButtonShown(i))
                        buttons.Add(GetButtonText(i));
                }

                if (buttons.Count > 0)
                    text += " [" + string.Join(", ", buttons) + "]";
            }

            return text;
        }

        private uint GetNumber(int field)
        {
            uint value;
            return uint.TryParse(m_fields[field], NumberStyles.None, CultureInfo.InvariantCulture, out value) ? value : 0;
        }

        private void SetNumber(int field, uint value)
        {
            // keep the text of the file when the value does not change (e.g. a leading zero)
            if (GetNumber(field) != value)
                m_fields[field] = value.ToString(CultureInfo.InvariantCulture);
        }

        private static string CleanToken(string key, string fallback)
        {
            // the client splits records on ',' and ';', so a key can not hold them or spaces
            string value = (key ?? string.Empty).Trim().Replace(",", string.Empty).Replace(";", string.Empty).Replace(" ", "_");
            return value.Length > 0 ? value : fallback;
        }
    }
}

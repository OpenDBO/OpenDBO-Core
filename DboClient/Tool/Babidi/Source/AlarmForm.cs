using System;
using System.Drawing;
using System.Windows.Forms;

namespace Babidi
{
    /// <summary>
    /// Edits the message type of one message: how the client shows it and, for a message box, its buttons.
    /// </summary>
    public sealed class AlarmForm : Form
    {
        private static readonly AlarmFlags[] s_flags =
        {
            AlarmFlags.MessageBox, AlarmFlags.LobbyMessageBox, AlarmFlags.ChatWarning, AlarmFlags.TimedNotice,
            AlarmFlags.ActionNotice, AlarmFlags.ChatNotice, AlarmFlags.Log, AlarmFlags.Console,
        };

        private static readonly string[] s_flagNames =
        {
            "Message box", "Lobby message box", "Chat warning", "Timed notice",
            "Action notice", "Chat notice", "Log", "Console",
        };

        private readonly string m_key;
        private readonly AlarmRecord m_record;
        private readonly CheckBox[] m_flagBoxes = new CheckBox[s_flags.Length];
        private readonly CheckBox m_popup = new CheckBox { Text = "Popup (modal)", AutoSize = true };
        private readonly CheckBox m_input = new CheckBox { Text = "Input box", AutoSize = true };
        private readonly CheckBox m_duplicate = new CheckBox { Text = "Accept duplicates", AutoSize = true };
        private readonly NumericUpDown m_value5 = new NumericUpDown { Maximum = uint.MaxValue, Width = 80 };
        private readonly NumericUpDown m_value7 = new NumericUpDown { Maximum = uint.MaxValue, Width = 80 };
        private readonly CheckBox[] m_buttonShown = new CheckBox[AlarmRecord.ButtonCount];
        private readonly TextBox[] m_buttonText = new TextBox[AlarmRecord.ButtonCount];
        private readonly TextBox[] m_buttonTooltip = new TextBox[AlarmRecord.ButtonCount];
        private readonly TextBox m_preview = new TextBox { ReadOnly = true, Dock = DockStyle.Fill };
        private readonly GroupBox m_boxGroup = new GroupBox { Text = "Message box", AutoSize = true, Dock = DockStyle.Fill };
        private bool m_filling;

        public AlarmForm(string key, AlarmRecord record)
        {
            m_key = key;
            m_record = record != null ? record.Clone() : AlarmRecord.CreateDefault();

            Text = "Message type: " + key;
            FormBorderStyle = FormBorderStyle.FixedDialog;
            MaximizeBox = false;
            MinimizeBox = false;
            ShowInTaskbar = false;
            StartPosition = FormStartPosition.CenterParent;
            AutoScaleMode = AutoScaleMode.Font;
            AutoSize = true;
            AutoSizeMode = AutoSizeMode.GrowAndShrink;
            Padding = new Padding(8);

            var layout = new TableLayoutPanel { ColumnCount = 1, AutoSize = true, Dock = DockStyle.Fill };
            layout.Controls.Add(CreateFlagGroup());
            layout.Controls.Add(CreateBoxGroup());
            layout.Controls.Add(CreatePreview());
            layout.Controls.Add(CreateButtons());
            Controls.Add(layout);

            Fill();
        }

        /// <summary>The edited record, or null when the message type was removed.</summary>
        public AlarmRecord Result { get; private set; }

        private Control CreateFlagGroup()
        {
            var group = new GroupBox { Text = "Shown as", AutoSize = true, Dock = DockStyle.Fill };
            var grid = new TableLayoutPanel { ColumnCount = 4, AutoSize = true, Dock = DockStyle.Fill, Padding = new Padding(4, 16, 4, 4) };
            for (int i = 0; i < s_flags.Length; ++i)
            {
                m_flagBoxes[i] = new CheckBox { Text = s_flagNames[i], AutoSize = true, Margin = new Padding(3, 3, 12, 3) };
                m_flagBoxes[i].CheckedChanged += OnChanged;
                grid.Controls.Add(m_flagBoxes[i]);
            }

            group.Controls.Add(grid);
            return group;
        }

        private Control CreateBoxGroup()
        {
            var grid = new TableLayoutPanel { ColumnCount = 4, AutoSize = true, Dock = DockStyle.Fill, Padding = new Padding(4, 16, 4, 4) };

            var options = new FlowLayoutPanel { AutoSize = true, WrapContents = false };
            options.Controls.Add(m_popup);
            options.Controls.Add(m_input);
            options.Controls.Add(m_duplicate);
            grid.Controls.Add(options, 0, 0);
            grid.SetColumnSpan(options, 4);

            var values = new FlowLayoutPanel { AutoSize = true, WrapContents = false };
            values.Controls.Add(new Label { Text = "Value 5:", AutoSize = true, Anchor = AnchorStyles.Left, Margin = new Padding(3, 6, 3, 3) });
            values.Controls.Add(m_value5);
            values.Controls.Add(new Label { Text = "Value 7:", AutoSize = true, Anchor = AnchorStyles.Left, Margin = new Padding(12, 6, 3, 3) });
            values.Controls.Add(m_value7);
            values.Controls.Add(new Label { Text = "(the client reads these but does not use them)", AutoSize = true, ForeColor = SystemColors.GrayText, Margin = new Padding(8, 6, 3, 3) });
            grid.Controls.Add(values, 0, 1);
            grid.SetColumnSpan(values, 4);

            grid.Controls.Add(new Label { Text = "Shown", AutoSize = true }, 0, 2);
            grid.Controls.Add(new Label { Text = "Button text (key of the text file)", AutoSize = true }, 1, 2);
            grid.Controls.Add(new Label { Text = "Tooltip (key, or NO_TOOLTIP)", AutoSize = true }, 2, 2);

            for (int i = 0; i < AlarmRecord.ButtonCount; ++i)
            {
                m_buttonShown[i] = new CheckBox { Text = "Button " + (i + 1), AutoSize = true };
                m_buttonText[i] = new TextBox { Width = 260 };
                m_buttonTooltip[i] = new TextBox { Width = 200 };
                m_buttonShown[i].CheckedChanged += OnChanged;
                m_buttonText[i].TextChanged += OnChanged;
                m_buttonTooltip[i].TextChanged += OnChanged;
                grid.Controls.Add(m_buttonShown[i], 0, 3 + i);
                grid.Controls.Add(m_buttonText[i], 1, 3 + i);
                grid.Controls.Add(m_buttonTooltip[i], 2, 3 + i);
            }

            m_popup.CheckedChanged += OnChanged;
            m_input.CheckedChanged += OnChanged;
            m_duplicate.CheckedChanged += OnChanged;
            m_value5.ValueChanged += OnChanged;
            m_value7.ValueChanged += OnChanged;

            m_boxGroup.Controls.Add(grid);
            return m_boxGroup;
        }

        private Control CreatePreview()
        {
            var group = new GroupBox { Text = "Line of the message type file", Dock = DockStyle.Fill, Height = 48 };
            m_preview.Margin = new Padding(4);
            var panel = new Panel { Dock = DockStyle.Fill, Padding = new Padding(4, 2, 4, 4) };
            panel.Controls.Add(m_preview);
            group.Controls.Add(panel);
            return group;
        }

        private Control CreateButtons()
        {
            var ok = new Button { Text = "OK", DialogResult = DialogResult.OK, AutoSize = true };
            var cancel = new Button { Text = "Cancel", DialogResult = DialogResult.Cancel, AutoSize = true };
            var remove = new Button { Text = "No message type", AutoSize = true };

            ok.Click += (sender, e) => Result = m_record.Clone();
            remove.Click += (sender, e) =>
            {
                Result = null;
                DialogResult = DialogResult.OK;
            };

            AcceptButton = ok;
            CancelButton = cancel;

            var panel = new FlowLayoutPanel { FlowDirection = FlowDirection.RightToLeft, AutoSize = true, Dock = DockStyle.Fill };
            panel.Controls.Add(cancel);
            panel.Controls.Add(ok);
            panel.Controls.Add(remove);
            return panel;
        }

        private void Fill()
        {
            m_filling = true;
            AlarmFlags flags = m_record.Flags;
            for (int i = 0; i < s_flags.Length; ++i)
                m_flagBoxes[i].Checked = (flags & s_flags[i]) != 0;

            m_popup.Checked = m_record.Popup;
            m_input.Checked = m_record.HasInput;
            m_duplicate.Checked = m_record.AcceptDuplicate;
            m_value5.Value = m_record.Value5;
            m_value7.Value = m_record.Value7;
            for (int i = 0; i < AlarmRecord.ButtonCount; ++i)
            {
                m_buttonShown[i].Checked = m_record.GetButtonShown(i);
                m_buttonText[i].Text = m_record.GetButtonText(i);
                m_buttonTooltip[i].Text = m_record.GetButtonTooltip(i);
            }

            m_filling = false;
            UpdatePreview();
        }

        private void OnChanged(object sender, EventArgs e)
        {
            if (m_filling)
                return;

            bool wasMessageBox = m_record.IsMessageBox;

            AlarmFlags flags = AlarmFlags.None;
            for (int i = 0; i < s_flags.Length; ++i)
            {
                if (m_flagBoxes[i].Checked)
                    flags |= s_flags[i];
            }

            m_record.Flags = flags;
            m_record.Popup = m_popup.Checked;
            m_record.HasInput = m_input.Checked;
            m_record.AcceptDuplicate = m_duplicate.Checked;
            m_record.Value5 = (uint)m_value5.Value;
            m_record.Value7 = (uint)m_value7.Value;
            for (int i = 0; i < AlarmRecord.ButtonCount; ++i)
            {
                m_record.SetButtonShown(i, m_buttonShown[i].Checked);
                m_record.SetButtonText(i, m_buttonText[i].Text);
                m_record.SetButtonTooltip(i, m_buttonTooltip[i].Text);
            }

            // a new message box gets the OK button most of the game's message boxes have
            if (!wasMessageBox && m_record.IsMessageBox && !HasAnyButton())
            {
                m_record.SetButtonShown(0, true);
                m_record.SetButtonText(0, "DST_MSG_BTN_OK");
                Fill();
                return;
            }

            UpdatePreview();
        }

        private bool HasAnyButton()
        {
            for (int i = 0; i < AlarmRecord.ButtonCount; ++i)
            {
                if (m_record.GetButtonShown(i))
                    return true;
            }

            return false;
        }

        private void UpdatePreview()
        {
            m_boxGroup.Enabled = m_record.IsMessageBox;
            m_preview.Text = m_key + "," + m_record + ";";
        }
    }
}

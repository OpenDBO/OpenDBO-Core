using System.Windows.Forms;

namespace Babidi
{
    /// <summary>Asks for one line of text.</summary>
    public sealed class InputForm : Form
    {
        private readonly TextBox m_text = new TextBox { Width = 360 };

        private InputForm(string title, string prompt)
        {
            Text = title;
            FormBorderStyle = FormBorderStyle.FixedDialog;
            MaximizeBox = false;
            MinimizeBox = false;
            ShowInTaskbar = false;
            StartPosition = FormStartPosition.CenterParent;
            AutoScaleMode = AutoScaleMode.Font;
            AutoSize = true;
            AutoSizeMode = AutoSizeMode.GrowAndShrink;
            Padding = new Padding(8);

            var ok = new Button { Text = "OK", DialogResult = DialogResult.OK, AutoSize = true };
            var cancel = new Button { Text = "Cancel", DialogResult = DialogResult.Cancel, AutoSize = true };
            AcceptButton = ok;
            CancelButton = cancel;

            var buttons = new FlowLayoutPanel { FlowDirection = FlowDirection.RightToLeft, AutoSize = true, Dock = DockStyle.Fill };
            buttons.Controls.Add(cancel);
            buttons.Controls.Add(ok);

            var layout = new TableLayoutPanel { ColumnCount = 1, AutoSize = true, Dock = DockStyle.Fill };
            layout.Controls.Add(new Label { Text = prompt, AutoSize = true });
            layout.Controls.Add(m_text);
            layout.Controls.Add(buttons);
            Controls.Add(layout);
        }

        /// <summary>The text entered, or null when cancelled.</summary>
        public static string Ask(IWin32Window owner, string title, string prompt)
        {
            using (var form = new InputForm(title, prompt))
                return form.ShowDialog(owner) == DialogResult.OK ? form.m_text.Text : null;
        }
    }
}

# Markdown To HTML HowTo

- Install Plugin `Markdown All in One` for VS Code
- Go to VS Code prefereces
  - Deselect `Markdown All in One > Convert image path to absolute`
  - Deselect `Markdown All in One > Include Vscode Stylesheets`
- Go to desired `.md` file and press CTRL+Shift+P to `Print Documents to HTML`
- OR select `Print Documents to HTML`

The new HTML files are almost ready to copy and paste into edX. Just the links
to images and a CSS files need to be adapted. Execute the script `fix_html.py`
to fix the HTML file.

```bash
python3 fix_html.py file.html
```


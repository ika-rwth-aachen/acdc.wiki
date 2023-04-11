#!/usr/bin/python

import sys


def insert_line_after_certain_string(filename, search_string, insert_string):
    """
    Finds in the file the string "search_string" and after this string, adds new
    string given by insert_string
    """

    with open(filename, 'r') as f:
        contents = f.readlines()

    line_present = False
    for line in contents:
        if line.strip().startswith(insert_string.strip()):
            line_present = True
            break
    
    if not line_present:
        line_index = None
        for i, line in enumerate(contents):
            if line.strip().startswith(search_string):
                line_index = i
                break

        if line_index is not None:
            contents.insert(line_index + 1, insert_string + "\n")

        with open(filename, 'w') as f:
            f.writelines(contents)


def main(file):
    if not file.endswith(".html"):
        exit("Invalid Input File")
    
    print("Processing File: ", file)

    # Insert CSS for Syntax Highlighting
    find_row = '<link href="https://cdn.jsdelivr.net/npm/katex-copytex@latest/dist/katex-copytex.min.css" rel="stylesheet" type="text/css">'
    highlight_css = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/Microsoft/vscode/extensions/markdown-language-features/media/highlight.css">'    
    insert_line_after_certain_string(file, find_row, highlight_css)


    # Update relative image links to absolute links
    with open(file, "r") as f:
        html = f.read()
                
    html = html.replace('src="../uploads/', 'src="https://raw.githubusercontent.com/wiki/ika-rwth-aachen/acdc/uploads/')
    html = html.replace('src="uploads/', 'src="https://raw.githubusercontent.com/wiki/ika-rwth-aachen/acdc/uploads/')

    print("Writing File: ", file)
    with open(file, 'w') as f:
        f.write(html)
    
    print("Finished")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        exit("Usage: python3 fix_html.py <html_file>")
    main(sys.argv[1])

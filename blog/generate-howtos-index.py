#!/usr/bin/env python3
"""Generate the how-tos index page from existing HTML files in the blog folder."""

import os
from pathlib import Path

blog_dir = Path("/home/creature/projects/web/blog")

# Find all howto .html files
howto_files = sorted(blog_dir.glob("*/-howto.html"))

if not howto_files:
    print("No how-to files found!")
else:
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>How-to Pages - Generative Art Techniques</title>
    <style>
        body {
            font-family: Georgia, serif;
            line-height: 1.8;
            max-width: 900px;
            margin: 40px auto;
            padding: 20px;
            background: #fdfbf7;
            color: #333;
        }
        h1 { 
            color: #2c5f2d; 
            border-bottom: 2px solid #4a8c46; 
            padding-bottom: 10px;
        }
        p { text-align: justify; }
        ul { list-style-type: none; padding: 0; }
        li {
            background: #fff;
            margin: 10px 0;
            padding: 15px;
            border-left: 3px solid #4a8c46;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            transition: transform 0.2s ease;
        }
        li:hover { transform: translateX(5px); }
        a { 
            color: #4a8c46; 
            text-decoration: none;
            font-weight: bold;
        }
        a:hover { text-decoration: underline; }
    </style>
</head>
<body>
    <h1>Generative Art How-to Guides</h1>
    <p>Welcome to my collection of tutorials on generative art techniques. Each page explains a technique in detail, includes code examples, and shows visual results. These guides are designed for both beginners and experienced artists looking to understand or experiment with algorithmic creativity.</p>
    
    <h2>Tutorials</h2>
    <ul>
"""

    for file_path in howto_files:
        # Extract the filename without path and extension
        name = file_path.name.replace(".html", "")
        # Clean up the title (remove date suffix if present)
        title = name.split("-")[0].replace("-", " ").title() + ": " + \
                " ".join(name.split("-")[1:]) if len(name.split("-")) > 1 else name.title() + ":"
        
        html_content += f"        <li><a href=\"../{file_path.name}\">{title}</a></li>\n"

    html_content += """    
    </ul>
    
    <p style="margin-top: 20px; font-style: italic;">
    Each tutorial is a standalone page you can read and learn from. They're also indexed by search engines, making it easier for others to discover these techniques through organic search. 
    </p>
    
    <p style="text-align: center; margin-top: 30px;">
        <a href="../index.html">← Back to Home</a>
    </p>
</body>
</html>
"""

    # Write the file
    output_path = blog_dir / "how-tos-index.html"
    with open(output_path, "w") as f:
        f.write(html_content)
    
    print(f"Generated how-tos index at {output_path}")
    print(f"Found {len(howto_files)} how-to tutorials")

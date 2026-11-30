
import json
import html


# Load rclone's directory listing
with open("drive.json", "r", encoding="utf-8") as f:
    entries = json.load(f)


# Each directory is represented by a node.
def new_node():
    return {
        "children": {},
        "direct_files": 0,
        "total_files": 0,
    }


root = new_node()


def get_directory(path):
    """Get or create a directory using its relative path."""
    node = root

    for part in path.split("/"):
        if not part:
            continue

        if part not in node["children"]:
            node["children"][part] = new_node()

        node = node["children"][part]

    return node


# Reconstruct the hierarchy
for entry in entries:
    path = entry.get("Path") or entry.get("Name", "")
    path = path.strip("/")

    if not path:
        continue

    is_dir = entry.get("IsDir", False)

    if is_dir:
        get_directory(path)
    else:
        parent_path = path.rpartition("/")[0]
        parent = get_directory(parent_path)
        parent["direct_files"] += 1


# Calculate recursive file counts
def calculate_totals(node):
    total = node["direct_files"]

    for child in node["children"].values():
        total += calculate_totals(child)

    node["total_files"] = total
    return total


calculate_totals(root)


# Generate HTML
def render_directory(name, node):
    name = html.escape(name)

    direct = node["direct_files"]
    total = node["total_files"]

    if direct == total:
        count = f"{direct} files"
    else:
        count = f"{direct} direct / {total} total files"

    children = sorted(
        node["children"].items(),
        key=lambda item: item[0].lower()
    )

    result = [
        '<li>',
        '<details open>',
        '<summary>',
        f'<span class="folder">{name}</span>',
        f'<span class="count">{count}</span>',
        '<span class="actions">',
        '<button onclick="toggleTree(this, true); event.preventDefault(); event.stopPropagation();">+</button>',
        '<button onclick="toggleTree(this, false); event.preventDefault(); event.stopPropagation();">−</button>',
        '</span>',
        '</summary>',
    ]

    if children:
        result.append('<ul>')

        for child_name, child_node in children:
            result.append(render_directory(child_name, child_node))

        result.append('</ul>')

    result.extend([
        '</details>',
        '</li>',
    ])

    return "\n".join(result)


tree = render_directory("My Drive", root)


document = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Google Drive Directory Tree</title>

<style>
    body {{
        font-family: system-ui, sans-serif;
        margin: 30px;
        background: #fafafa;
        color: #222;
    }}

    h1 {{
        font-size: 22px;
        margin-bottom: 20px;
    }}

    ul {{
        list-style: none;
        padding-left: 24px;
        margin: 4px 0;
    }}

    li {{
        margin: 4px 0;
    }}

    details > summary {{
        cursor: pointer;
        padding: 5px 8px;
        border-radius: 4px;
        display: flex;
        justify-content: flex-start;
        gap: 20px;
    }}

    details > summary:hover {{
        background: #eaeaea;
    }}

    .folder {{
        font-weight: 500;
    }}

    .count {{
        color: #777;
        font-size: 13px;
        white-space: nowrap;
    }}

    .controls {{
        margin-bottom: 20px;
    }}

    button {{
        padding: 6px 12px;
        margin-right: 6px;
        cursor: pointer;
    }}

    .actions {{
        display: flex;
        gap: 3px;
    }}

    .actions button {{
        padding: 0 6px;
        font-size: 12px;
        border: 1px solid #ccc;
        border-radius: 3px;
        background: #fff;
        color: #555;
    }}

    .actions button:hover {{
        background: #ddd;
    }}

</style>
</head>

<body>

<h1>Google Drive Directory Tree</h1>

<div class="controls">
    <button onclick="setAll(true)">Expand all</button>
    <button onclick="setAll(false)">Collapse all</button>
</div>

<ul>
{tree}
</ul>

<script>
function toggleTree(button, expanded) {{
    const details = button.closest("details");

    details.querySelectorAll("details").forEach(d => {{
        d.open = expanded;
    }});

    details.open = expanded;
}}
function setAll(expanded) {{
    document.querySelectorAll("details").forEach(d => {{
        d.open = expanded;
    }});
}}
</script>

</body>
</html>
"""


with open("drive-tree.html", "w", encoding="utf-8") as f:
    f.write(document)


print("Generated drive-tree.html")
print(f"Total files: {root['total_files']}")
print(f"Top-level directories: {len(root['children'])}")

import os
import glob

# Read index.html to extract the new footer
with open('c:/Users/patil/Desktop/automotive/index.html', 'r', encoding='utf-8') as f:
    index_content = f.read()

# The footer starts at <!-- FOOTER --> and goes to the end of the file.
footer_start_idx = index_content.find('<!-- FOOTER -->')
if footer_start_idx == -1:
    print("Could not find footer in index.html")
    exit(1)

new_footer = index_content[footer_start_idx:]

# Files to update
files_to_update = [
    'services.html', 'process.html', 'booking.html', 'blogs.html', 'clients.html'
]

for file in files_to_update:
    filepath = f'c:/Users/patil/Desktop/automotive/{file}'
    if not os.path.exists(filepath):
        continue
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    target_start_idx = content.find('<!-- FOOTER -->')
    if target_start_idx != -1:
        # replace from <!-- FOOTER --> to the end of the file
        new_content = content[:target_start_idx] + new_footer
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {file}")
    else:
        print(f"Footer start not found in {file}")

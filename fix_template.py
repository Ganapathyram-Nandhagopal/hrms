import os

def fix_file():
    file_path = r"c:\Users\Ganapathyram\OneDrive - Xmplar Management Solutions P Ltd\Desktop\horilla\templates\index.html"
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Fix split if tag
    broken_part_lf = '{% if request.user|any_permission:\'base\' or perms.attendance.view_attendancevalidationcondition\n                        %}'
    broken_part_crlf = '{% if request.user|any_permission:\'base\' or perms.attendance.view_attendancevalidationcondition\r\n                        %}'
    
    fixed_part = '{% if request.user|any_permission:\'base\' or perms.attendance.view_attendancevalidationcondition %}'

    if broken_part_lf in content:
        print("Found broken part (LF). Fixing...")
        content = content.replace(broken_part_lf, fixed_part)
    elif broken_part_crlf in content:
        print("Found broken part (CRLF). Fixing...")
        content = content.replace(broken_part_crlf, fixed_part)
    else:
        print("Broken part not found (might be already fixed).")

    # Fix double endif
    # We need to be careful with whitespace.
    # The file view showed 4 spaces indentation.
    
    # Let's try to find the specific block at the end of the file
    double_endif_block = """    </script>
    {% endif %}
    {% endif %}
    <script>"""
    
    single_endif_block = """    </script>
    {% endif %}
    <script>"""
    
    if double_endif_block in content:
        print("Found double endif block. Fixing...")
        content = content.replace(double_endif_block, single_endif_block)
    else:
        # Try with CRLF
        double_endif_block_crlf = double_endif_block.replace("\n", "\r\n")
        single_endif_block_crlf = single_endif_block.replace("\n", "\r\n")
        
        if double_endif_block_crlf in content:
            print("Found double endif block (CRLF). Fixing...")
            content = content.replace(double_endif_block_crlf, single_endif_block_crlf)
        else:
             print("Double endif block not found.")

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

    print("File updated successfully.")

if __name__ == "__main__":
    fix_file()

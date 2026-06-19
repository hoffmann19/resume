#!/usr/bin/env python3
import os
import re
import sys

def parse_markdown(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Parse front matter
    fm_match = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
    front_matter = {}
    body = content
    if fm_match:
        yaml_text = fm_match.group(1)
        body = content[fm_match.end():]
        # Multi-line value support for YAML (e.g. summary)
        current_key = None
        current_val_lines = []
        for line in yaml_text.split('\n'):
            line_stripped = line.strip()
            if not line_stripped or line_stripped.startswith('#'):
                continue
            # Check if this line starts a new key: value
            match = re.match(r'^([a-zA-Z0-9_\-]+)\s*:\s*(.*)$', line)
            if match:
                if current_key:
                    front_matter[current_key] = ' '.join(current_val_lines).strip().strip('"').strip("'")
                current_key = match.group(1)
                val = match.group(2).strip()
                if val in ('>', '|'):
                    current_val_lines = []
                else:
                    current_val_lines = [val]
            else:
                if current_key:
                    current_val_lines.append(line.strip())
        if current_key:
            front_matter[current_key] = ' '.join(current_val_lines).strip().strip('"').strip("'")

    # 2. Helper to replace inline markdown
    def inline_md(text):
        text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
        text = re.sub(r'\*(.*?)\*', r'<em>\1</em>', text)
        text = re.sub(r'`(.*?)`', r'<code>\1</code>', text)
        text = re.sub(r'\[(.*?)\]\((.*?)\)', r'<a href="\2">\1</a>', text)
        return text

    # Parse sections based on '# Heading'
    sections = {}
    current_section = None
    section_content = []

    for line in body.split('\n'):
        if line.startswith('# '):
            if current_section:
                sections[current_section] = '\n'.join(section_content).strip()
            current_section = line[2:].strip().lower()
            section_content = []
        else:
            if current_section is not None:
                section_content.append(line)
    if current_section:
        sections[current_section] = '\n'.join(section_content).strip()

    # A. Professional Experience
    experience_html = []
    exp_key = [k for k in sections.keys() if 'experience' in k]
    if exp_key:
        exp_text = sections[exp_key[0]]
        role_blocks = re.split(r'\n##\s+', '\n' + exp_text)
        for block in role_blocks:
            block = block.strip()
            if not block:
                continue
            lines = block.split('\n')
            header_line = lines[0].strip()
            # Match separator e.g., " — ", " - ", " | "
            parts = re.split(r'\s+[\-\—\|]\s+', header_line, maxsplit=1)
            job_title = parts[0]
            company = parts[1] if len(parts) > 1 else ""

            dates = ""
            bullets = []
            for line in lines[1:]:
                line = line.strip()
                if not line:
                    continue
                if (line.startswith('**') and line.endswith('**')) or (line.startswith('*') and line.endswith('*')) or (not line.startswith('-') and not line.startswith('*') and not dates):
                    dates = line.strip('*').strip('_').strip()
                elif line.startswith('-') or line.startswith('*'):
                    bullet_text = re.sub(r'^[\-\*]\s+', '', line).strip()
                    is_deep = False
                    if bullet_text.startswith('[deep]'):
                        is_deep = True
                        bullet_text = bullet_text[6:].strip()
                    elif bullet_text.startswith('[details-only]'):
                        is_deep = True
                        bullet_text = bullet_text[14:].strip()
                    elif bullet_text.startswith('[details]'):
                        is_deep = True
                        bullet_text = bullet_text[9:].strip()
                    
                    bullets.append((bullet_text, is_deep))

            role_html = []
            role_html.append('        <div class="role-block">')
            role_html.append('          <div class="role-header">')
            if company:
                role_html.append(f'            <h3 class="role-title">{job_title} <span class="role-company">— {company}</span></h3>')
            else:
                role_html.append(f'            <h3 class="role-title">{job_title}</h3>')
            role_html.append(f'            <span class="role-dates">{dates}</span>')
            role_html.append('          </div>')
            role_html.append('          <ul class="bullet-list">')
            for b_text, is_deep in bullets:
                li_class = ' class="details-only"' if is_deep else ''
                role_html.append(f'            <li{li_class}>{inline_md(b_text)}</li>')
            role_html.append('          </ul>')
            role_html.append('        </div>')
            
            experience_html.append('\n'.join(role_html))

    # B. Core Skills
    skills_html = []
    skills_key = [k for k in sections.keys() if 'skills' in k]
    if skills_key:
        skills_text = sections[skills_key[0]]
        for line in skills_text.split('\n'):
            line = line.strip()
            if not line:
                continue
            # Match "- **Category**: Values" or "- Category: Values"
            m = re.match(r'^[\-\*]\s+(?:\*\*(.*?)\*\*|([^:]+))\s*:\s*(.*)$', line)
            if m:
                cat = m.group(1) or m.group(2)
                vals = m.group(3)
                cat_html = []
                cat_html.append('          <div class="skill-cat">')
                cat_html.append(f'            <div class="skill-cat-title">{inline_md(cat)}</div>')
                cat_html.append(f'            <div class="skill-cat-vals">{inline_md(vals)}</div>')
                cat_html.append('          </div>')
                skills_html.append('\n'.join(cat_html))

    # C. Education
    education_html = []
    edu_key = [k for k in sections.keys() if 'education' in k]
    if edu_key:
        edu_text = sections[edu_key[0]]
        edu_blocks = re.split(r'\n##\s+', '\n' + edu_text)
        for block in edu_blocks:
            block = block.strip()
            if not block:
                continue
            lines = block.split('\n')
            header_line = lines[0].strip()
            parts = re.split(r'\s+[\-\—\|]\s+', header_line, maxsplit=1)
            degree = parts[0]
            school = parts[1] if len(parts) > 1 else ""

            dates = ""
            for line in lines[1:]:
                line = line.strip()
                if not line:
                    continue
                if (line.startswith('**') and line.endswith('**')) or (line.startswith('*') and line.endswith('*')) or (not line.startswith('-') and not line.startswith('*') and not dates):
                    dates = line.strip('*').strip('_').strip()

            edu_html = []
            edu_html.append('        <div class="role-header">')
            if school:
                edu_html.append(f'          <h3 class="role-title">{degree} <span class="role-company">— {school}</span></h3>')
            else:
                edu_html.append(f'          <h3 class="role-title">{degree}</h3>')
            edu_html.append(f'          <span class="role-dates">{dates}</span>')
            edu_html.append('        </div>')
            education_html.append('\n'.join(edu_html))

    return {
        'front_matter': front_matter,
        'experience_html': '\n\n'.join(experience_html),
        'skills_html': '\n\n'.join(skills_html),
        'education_html': '\n\n'.join(education_html)
    }

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    md_path = os.path.join(base_dir, 'resume.md')
    template_path = os.path.join(base_dir, 'resume_template.html')
    output_html_paths = [
        os.path.join(base_dir, 'resume.html'),
        os.path.join(base_dir, 'index.html')
    ]

    if not os.path.exists(md_path):
        print(f"Error: {md_path} not found.")
        sys.exit(1)
    if not os.path.exists(template_path):
        print(f"Error: {template_path} not found.")
        sys.exit(1)

    print("Parsing resume.md...")
    data = parse_markdown(md_path)

    print("Reading resume_template.html...")
    with open(template_path, 'r', encoding='utf-8') as f:
        template = f.read()

    # Perform substitutions
    html_content = template
    fm = data['front_matter']
    for field in ['name', 'title', 'email', 'phone', 'location', 'summary']:
        val = fm.get(field, '')
        html_content = html_content.replace(f'{{{{ {field} }}}}', val)

    html_content = html_content.replace('{{ experience_html }}', data['experience_html'])
    html_content = html_content.replace('{{ skills_html }}', data['skills_html'])
    html_content = html_content.replace('{{ education_html }}', data['education_html'])

    for out_path in output_html_paths:
        print(f"Writing {os.path.basename(out_path)}...")
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(html_content)

    print("Successfully built resume.html and index.html!")

if __name__ == '__main__':
    main()

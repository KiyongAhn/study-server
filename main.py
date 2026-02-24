from fastapi import FastAPI, HTTPException, Form
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, timedelta
import json
import os
import glob
import re

app = FastAPI(title="Active Recall Study System", version="1.0.0")

# Constants - use absolute path based on script location
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
STUDY_DIR = os.getenv("STUDY_NOTES_DIR", os.path.join(SCRIPT_DIR, "notes"))
REVIEWS_DIR = os.path.join(STUDY_DIR, "reviews")
STATE_FILE = os.path.join(STUDY_DIR, ".study_state.json")


def convert_markdown_tables(text):
    """Convert markdown tables to HTML tables"""
    lines = text.split('\n')
    result = []
    i = 0
    
    while i < len(lines):
        line = lines[i]
        
        # Check if this is a table row (starts with |)
        if line.strip().startswith('|') and '|' in line[1:]:
            # Found table start
            table_rows = []
            
            # Collect all table rows
            while i < len(lines) and lines[i].strip().startswith('|'):
                table_rows.append(lines[i])
                i += 1
            
            # Parse table
            if len(table_rows) >= 2:  # Need header and separator
                # First row is header
                header_row = table_rows[0]
                headers = [cell.strip() for cell in header_row.split('|')[1:-1]]
                
                # Second row should be separator (|---|), skip it
                # Remaining rows are data
                data_rows = table_rows[2:] if len(table_rows) > 2 else []
                
                # Build HTML table
                html_table = '<table class="md-table">\n<thead>\n<tr>'
                for header in headers:
                    html_table += f'<th>{header}</th>'
                html_table += '</tr>\n</thead>\n<tbody>\n'
                
                for row in data_rows:
                    cells = [cell.strip() for cell in row.split('|')[1:-1]]
                    html_table += '<tr>'
                    for cell in cells:
                        html_table += f'<td>{cell}</td>'
                    html_table += '</tr>\n'
                
                html_table += '</tbody>\n</table>'
                result.append(html_table)
            else:
                # Not a valid table, just add the lines
                result.extend(table_rows)
        else:
            result.append(line)
            i += 1
    
    return '\n'.join(result)


# Spaced repetition intervals (days)
INTERVALS = {
    1: 1,    # 1st review: 1 day later
    2: 3,    # 2nd review: 3 days later  
    3: 7,    # 3rd review: 7 days later
    4: 30,   # 4th review: 30 days later
    5: 90    # Mastered: 90 days later
}

class StudyCard(BaseModel):
    id: str
    title: str
    source: str
    type: str
    created: str
    next_review: str
    stage: int
    status: str

class ReviewSubmission(BaseModel):
    card_id: str
    score: int  # 1-5
    notes: Optional[str] = ""

class DashboardStats(BaseModel):
    total_cards: int
    due_today: int
    due_this_week: int
    mastered: int

def parse_card_file(filepath: str) -> Optional[StudyCard]:
    """Parse a study card markdown file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extract title from first heading
        title_match = re.search(r'^# (.+)$', content, re.MULTILINE)
        title = title_match.group(1) if title_match else os.path.basename(filepath)
        
        # Extract metadata from "## Metadata" section
        metadata_match = re.search(r'## Metadata\s*\n(.*?)(?=\n## |$)', content, re.DOTALL)
        if not metadata_match:
            # Fallback: use file modification date
            stat = os.stat(filepath)
            created = datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d")
            return StudyCard(
                id=os.path.basename(filepath).replace('.md', ''),
                title=title,
                source="Unknown",
                type="unknown",
                created=created,
                next_review=created,
                stage=1,
                status="📅 Due"
            )
        
        metadata = metadata_match.group(1)
        
        # Parse fields from bullet point format: - **Field**: value
        source_match = re.search(r'\*\*Source\*\*:\s*(.+)', metadata)
        source = source_match.group(1).strip() if source_match else "Unknown"
        
        type_match = re.search(r'\*\*Type\*\*:\s*(.+)', metadata)
        type_val = type_match.group(1).strip() if type_match else "unknown"
        
        created_match = re.search(r'\*\*Created\*\*:\s*(.+)', metadata)
        created = created_match.group(1).strip() if created_match else "2026-01-01"
        
        next_review_match = re.search(r'\*\*Next Review\*\*:\s*(.+)', metadata)
        next_review = next_review_match.group(1).strip() if next_review_match else created
        
        stage_match = re.search(r'\*\*Review Stage\*\*:\s*(\d)', metadata)
        stage = int(stage_match.group(1)) if stage_match else 1
        
        # Determine status
        today = datetime.now().date()
        next_date = datetime.strptime(next_review, "%Y-%m-%d").date()
        
        if next_date <= today:
            status = "📅 Due"
        elif (next_date - today).days <= 3:
            status = "⏳ Soon"
        else:
            status = "✅ Later"
        
        return StudyCard(
            id=os.path.basename(filepath).replace('.md', ''),
            title=title,
            source=source,
            type=type_val,
            created=created,
            next_review=next_review,
            stage=stage,
            status=status
        )
    except Exception as e:
        print(f"Error parsing {filepath}: {e}")
        return None

def get_all_cards() -> List[StudyCard]:
    """Get all study cards"""
    cards = []
    if os.path.exists(REVIEWS_DIR):
        for filepath in glob.glob(os.path.join(REVIEWS_DIR, "*.md")):
            card = parse_card_file(filepath)
            if card:
                cards.append(card)
    return sorted(cards, key=lambda x: x.next_review)

def calculate_next_review(score: int, current_stage: int) -> tuple:
    """Calculate next review date and stage based on score"""
    today = datetime.now().date()
    
    if score >= 4:
        # Good recall - advance to next stage
        new_stage = min(current_stage + 1, 5)
        days = INTERVALS.get(new_stage, 30)
    elif score == 3:
        # Partial - stay at same stage
        new_stage = current_stage
        days = INTERVALS.get(current_stage, 1)
    else:
        # Poor - reset to stage 1
        new_stage = 1
        days = 1
    
    next_date = today + timedelta(days=days)
    return next_date.strftime("%Y-%m-%d"), new_stage

# API Routes

@app.get("/")
async def root():
    return {
        "message": "Active Recall Study System API",
        "docs": "/docs",
        "dashboard": "/dashboard"
    }

@app.get("/api/cards", response_model=List[StudyCard])
async def get_cards(status: Optional[str] = None):
    """Get all study cards, optionally filtered by status"""
    cards = get_all_cards()
    if status:
        cards = [c for c in cards if c.status == status]
    return cards

@app.get("/api/cards/today", response_model=List[StudyCard])
async def get_todays_cards():
    """Get cards due for review today"""
    cards = get_all_cards()
    return [c for c in cards if c.status == "📅 Due"]

@app.get("/api/cards/{card_id}")
async def get_card(card_id: str):
    """Get a specific card with full content (JSON API)"""
    filepath = os.path.join(REVIEWS_DIR, f"{card_id}.md")
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="Card not found")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    return {"id": card_id, "content": content}

@app.get("/cards/{card_id}", response_class=HTMLResponse)
async def view_card_html(card_id: str):
    """View a card as formatted HTML"""
    filepath = os.path.join(REVIEWS_DIR, f"{card_id}.md")
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="Card not found")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract title
    title_match = re.search(r'^# (.+)$', content, re.MULTILINE)
    title = title_match.group(1) if title_match else card_id
    
    # Simple markdown to HTML conversion
    html_content = content
    
    # Protect code blocks temporarily
    code_blocks = []
    def save_code_block(match):
        code_blocks.append(match.group(0))
        return f"{{{{CODE_BLOCK_{len(code_blocks)-1}}}}}"
    
    html_content = re.sub(r'```(\w+)?\n(.*?)```', save_code_block, html_content, flags=re.DOTALL)
    
    # Protect tables temporarily
    tables = []
    def save_table(match):
        tables.append(match.group(0))
        return f"{{{{TABLE_{len(tables)-1}}}}}"
    
    # Find and save markdown tables
    table_pattern = r'(?:^\|.+\|\n)+'
    html_content = re.sub(table_pattern, save_table, html_content, flags=re.MULTILINE)
    
    # Convert single newlines to <br> (before markdown conversion)
    # This preserves line breaks in the original text
    html_content = html_content.replace('\n', '<br>\n')
    
    # Restore code blocks
    for i, block in enumerate(code_blocks):
        html_content = html_content.replace(f"{{{{CODE_BLOCK_{i}}}}}", block)
    
    # Restore tables
    for i, table in enumerate(tables):
        html_content = html_content.replace(f"{{{{TABLE_{i}}}}}", table)
    
    # Now convert markdown to HTML
    # Convert headers
    html_content = re.sub(r'^# (.+)$', r'<h1>\1</h1>', html_content, flags=re.MULTILINE)
    html_content = re.sub(r'^## (.+)$', r'<h2>\1</h2>', html_content, flags=re.MULTILINE)
    html_content = re.sub(r'^### (.+)$', r'<h3>\1</h3>', html_content, flags=re.MULTILINE)
    
    # Convert bold
    html_content = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html_content)
    
    # Convert italic
    html_content = re.sub(r'\*(.+?)\*', r'<em>\1</em>', html_content)
    
    # Convert code blocks (now process them)
    html_content = re.sub(r'```(\w+)?\n(.*?)```', r'<pre><code>\2</code></pre>', html_content, flags=re.DOTALL)
    
    # Convert inline code
    html_content = re.sub(r'`(.+?)`', r'<code>\1</code>', html_content)
    
    # Convert horizontal rules
    html_content = re.sub(r'^---$', r'<hr>', html_content, flags=re.MULTILINE)
    
    # Convert bullet points (use <li class="bullet">)
    html_content = re.sub(r'^\s*- (.+)$', r'<li class="bullet-item">\1</li>', html_content, flags=re.MULTILINE)
    
    # Wrap bullet lists
    html_content = re.sub(r'(<li class="bullet-item">.+</li>\n)+', r'<ul>\g<0></ul>', html_content)
    
    # Convert numbered lists (use <li class="numbered">)
    html_content = re.sub(r'^\s*\d+\. (.+)$', r'<li class="numbered-item">\1</li>', html_content, flags=re.MULTILINE)
    
    # Wrap numbered lists
    html_content = re.sub(r'(<li class="numbered-item">.+</li>\n)+', r'<ol>\g<0></ol>', html_content)
    
    # Convert tables
    html_content = convert_markdown_tables(html_content)
    
    # Clean up: remove <br> right before/after block elements
    # This removes <br> before opening or closing block tags
    html_content = re.sub(r'<br>\s*(</?(?:h[1-6]|ul|ol|table|pre|hr|div|p|blockquote|li)[^>]*>)', r'\1', html_content)
    
    # Also remove <br> after block elements (like </h2>, </ul>, etc.)
    html_content = re.sub(r'(</(?:h[1-6]|ul|ol|table|pre|hr|div|p|blockquote)>)(?:<br>\s*)+', r'\1', html_content)
    
    # Convert remaining double <br><br> to paragraphs
    html_content = re.sub(r'(?:<br>\s*){2,}', '</p><p>', html_content)
    
    # Remove trailing <br> at the end of content before closing tags
    html_content = re.sub(r'<br>\s*(</(?:body|html|div|section|article)>)', r'\1', html_content)
    
    # Wrap loose text in paragraphs
    # This is tricky - let's just ensure the content is properly formatted
    
    # Wrap in HTML template
    html = f"""
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - Study Card</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: #f5f5f5;
            line-height: 1.6;
            padding: 20px;
        }}
        .container {{
            max-width: 900px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
            padding: 40px;
            overflow-x: auto;
        }}
        .back-btn {{
            display: inline-block;
            padding: 10px 20px;
            background: #667eea;
            color: white;
            text-decoration: none;
            border-radius: 8px;
            margin-bottom: 20px;
        }}
        .back-btn:hover {{ background: #5a67d8; }}
        h1 {{
            color: #333;
            font-size: 2rem;
            margin-bottom: 30px;
            padding-bottom: 15px;
            border-bottom: 3px solid #667eea;
        }}
        h2 {{
            color: #667eea;
            font-size: 1.5rem;
            margin-top: 30px;
            margin-bottom: 15px;
        }}
        h3 {{
            color: #555;
            font-size: 1.2rem;
            margin-top: 20px;
            margin-bottom: 10px;
        }}
        p {{
            margin-bottom: 15px;
            color: #444;
        }}
        strong {{ color: #333; }}
        ul, ol {{
            margin-left: 0;
            margin-bottom: 15px;
            padding-left: 25px;
        }}
        li {{
            margin-bottom: 8px;
            color: #444;
        }}
        li.bullet-item, li.numbered-item {{
            margin-bottom: 8px;
            color: #444;
            list-style-position: outside;
        }}
        ul li.bullet-item {{
            list-style-type: disc;
        }}
        ol li.numbered-item {{
            list-style-type: decimal;
        }}
        pre {{
            background: #f8f9fa;
            padding: 15px;
            border-radius: 8px;
            overflow-x: auto;
            margin: 15px 0;
        }}
        code {{
            font-family: 'Monaco', 'Menlo', monospace;
            background: #f1f1f1;
            padding: 2px 6px;
            border-radius: 4px;
            font-size: 0.9em;
        }}
        pre code {{
            background: none;
            padding: 0;
        }}
        hr {{
            border: none;
            border-top: 2px solid #e0e0e0;
            margin: 30px 0;
        }}
        table.md-table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        table.md-table th {{
            background: #667eea;
            color: white;
            padding: 12px 15px;
            text-align: left;
            font-weight: 600;
        }}
        table.md-table td {{
            border: 1px solid #e0e0e0;
            padding: 12px 15px;
        }}
        table.md-table tr:nth-child(even) {{
            background: #f8f9fa;
        }}
        table.md-table tr:hover {{
            background: #f0f0f0;
        }}
        table.md-table thead tr:first-child th:first-child {{
            border-top-left-radius: 8px;
        }}
        table.md-table thead tr:first-child th:last-child {{
            border-top-right-radius: 8px;
        }}
        .section {{
            margin-bottom: 30px;
        }}
        @media (max-width: 768px) {{
            .container {{ padding: 20px; }}
            h1 {{ font-size: 1.5rem; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <a href="/dashboard" class="back-btn">← Back to Dashboard</a>
        <div style="float: right; margin-top: 10px;">
            <a href="/cards/{card_id}/edit" class="back-btn" style="background: #1dd1a1;">✏️ Edit</a>
        </div>
        <div style="clear: both;"></div>
        {html_content}
    </div>
</body>
</html>
    """
    return html


@app.get("/cards/{card_id}/edit", response_class=HTMLResponse)
async def edit_card_html(card_id: str):
    """Edit a card - show raw markdown"""
    filepath = os.path.join(REVIEWS_DIR, f"{card_id}.md")
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="Card not found")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract title
    title_match = re.search(r'^# (.+)$', content, re.MULTILINE)
    title = title_match.group(1) if title_match else card_id
    
    # Escape HTML special chars for textarea
    content_escaped = content.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    
    html = f"""
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>✏️ Edit: {title}</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: #f5f5f5;
            min-height: 100vh;
            padding: 20px;
        }}
        .container {{
            max-width: 1000px;
            margin: 0 auto;
        }}
        .header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
        }}
        h1 {{
            color: #333;
            font-size: 1.8rem;
        }}
        .btn {{
            display: inline-block;
            padding: 10px 20px;
            border-radius: 8px;
            text-decoration: none;
            font-weight: bold;
            transition: all 0.2s;
            border: none;
            cursor: pointer;
        }}
        .btn-secondary {{
            background: #666;
            color: white;
        }}
        .btn-secondary:hover {{ background: #555; }}
        .btn-primary {{
            background: #667eea;
            color: white;
        }}
        .btn-primary:hover {{ background: #5a67d8; }}
        .editor-card {{
            background: white;
            border-radius: 15px;
            padding: 30px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        }}
        .editor-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
        }}
        .editor-title {{
            font-size: 1.2rem;
            color: #333;
            font-weight: bold;
        }}
        .editor-meta {{
            color: #666;
            font-size: 0.9rem;
        }}
        textarea {{
            width: 100%;
            min-height: 600px;
            padding: 20px;
            border: 2px solid #e0e0e0;
            border-radius: 10px;
            font-family: 'Monaco', 'Menlo', 'Ubuntu Mono', monospace;
            font-size: 14px;
            line-height: 1.6;
            resize: vertical;
            background: #fafafa;
        }}
        textarea:focus {{
            outline: none;
            border-color: #667eea;
            background: white;
        }}
        .actions {{
            margin-top: 20px;
            display: flex;
            gap: 10px;
            justify-content: flex-end;
        }}
        .tips {{
            background: #fff3cd;
            border: 1px solid #ffc107;
            border-radius: 8px;
            padding: 15px;
            margin-bottom: 20px;
        }}
        .tips h3 {{
            color: #856404;
            margin-bottom: 10px;
            font-size: 1rem;
        }}
        .tips ul {{
            margin-left: 20px;
            color: #856404;
            font-size: 0.9rem;
        }}
        .tips li {{
            margin: 5px 0;
        }}
        @media (max-width: 768px) {{
            .header {{ flex-direction: column; align-items: flex-start; gap: 10px; }}
            h1 {{ font-size: 1.3rem; }}
            textarea {{ min-height: 400px; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>✏️ Edit: {title}</h1>
            <a href="/cards/{card_id}" class="btn btn-secondary">← View Mode</a>
        </div>
        
        <div class="tips">
            <h3>💡 Markdown Tips</h3>
            <ul>
                <li><code># Title</code> - Main heading</li>
                <li><code>## Section</code> - Sub heading</li>
                <li><code>**bold**</code> - <strong>bold</strong></li>
                <li><code>- item</code> - Bullet list</li>
                <li><code>| col1 | col2 |</code> - Table</li>
                <li><code>```code```</code> - Code block</li>
            </ul>
        </div>
        
        <form action="/cards/{card_id}/save" method="post">
            <div class="editor-card">
                <div class="editor-header">
                    <span class="editor-title">{card_id}.md</span>
                    <span class="editor-meta">Markdown</span>
                </div>
                <textarea name="content" id="content" spellcheck="false">{content_escaped}</textarea>
                <div class="actions">
                    <a href="/cards/{card_id}" class="btn btn-secondary">Cancel</a>
                    <button type="submit" class="btn btn-primary">💾 Save Changes</button>
                </div>
            </div>
        </form>
    </div>
    
    <script>
        // Auto-save to localStorage as draft
        const textarea = document.getElementById('content');
        const draftKey = 'draft_{card_id}';
        
        // Load draft if exists
        const draft = localStorage.getItem(draftKey);
        if (draft && draft !== textarea.value) {{
            if (confirm('Unsaved draft found. Restore?')) {{
                textarea.value = draft;
            }}
        }}
        
        // Save draft on change
        let timeout;
        textarea.addEventListener('input', () => {{
            clearTimeout(timeout);
            timeout = setTimeout(() => {{
                localStorage.setItem(draftKey, textarea.value);
                console.log('Draft saved');
            }}, 1000);
        }});
        
        // Clear draft on form submit
        document.querySelector('form').addEventListener('submit', () => {{
            localStorage.removeItem(draftKey);
        }});
        
        // Tab key support in textarea
        textarea.addEventListener('keydown', (e) => {{
            if (e.key === 'Tab') {{
                e.preventDefault();
                const start = textarea.selectionStart;
                const end = textarea.selectionEnd;
                textarea.value = textarea.value.substring(0, start) + '    ' + textarea.value.substring(end);
                textarea.selectionStart = textarea.selectionEnd = start + 4;
            }}
        }});
    </script>
</body>
</html>
    """
    return html


@app.post("/cards/{card_id}/save", response_class=HTMLResponse)
async def save_card_html(card_id: str, content: str = Form(...)):
    """Save edited card content"""
    filepath = os.path.join(REVIEWS_DIR, f"{card_id}.md")
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="Card not found")
    
    # Write the edited content
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    # Return success page
    html = f"""
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>✅ Saved</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }}
        .success-card {{
            background: white;
            padding: 50px;
            border-radius: 20px;
            text-align: center;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            max-width: 400px;
            animation: slideIn 0.5s ease-out;
        }}
        @keyframes slideIn {{
            from {{ opacity: 0; transform: translateY(-30px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        .icon {{ font-size: 4rem; margin-bottom: 20px; }}
        h1 {{ color: #1dd1a1; margin-bottom: 15px; }}
        p {{ color: #666; margin-bottom: 25px; }}
        .btn {{
            display: inline-block;
            padding: 12px 25px;
            background: #667eea;
            color: white;
            text-decoration: none;
            border-radius: 8px;
            margin: 5px;
        }}
        .btn:hover {{ background: #5a67d8; }}
    </style>
</head>
<body>
    <div class="success-card">
        <div class="icon">💾</div>
        <h1>Saved!</h1>
        <p>Changes to <strong>{card_id}</strong> have been saved.</p>
        <div>
            <a href="/cards/{card_id}" class="btn">View Card</a>
            <a href="/cards/{card_id}/edit" class="btn">Keep Editing</a>
            <a href="/dashboard" class="btn">Dashboard</a>
        </div>
    </div>
</body>
</html>
    """
    return html


@app.post("/api/reviews")
async def submit_review(submission: ReviewSubmission):
    """Submit a review score and update card"""
    filepath = os.path.join(REVIEWS_DIR, f"{submission.card_id}.md")
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="Card not found")
    
    # Read current content
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Parse current stage
    stage_match = re.search(r'\*\*Review Stage\*\*:\s*(\d)', content)
    current_stage = int(stage_match.group(1)) if stage_match else 1
    
    # Calculate next review
    next_date, new_stage = calculate_next_review(submission.score, current_stage)
    
    # Update content
    today = datetime.now().strftime("%Y-%m-%d")
    
    # Update metadata
    content = re.sub(
        r'\*\*Next Review\*\*:\s*\d{4}-\d{2}-\d{2}',
        f'**Next Review**: {next_date}',
        content
    )
    content = re.sub(
        r'\*\*Review Stage\*\*:\s*\d',
        f'**Review Stage**: {new_stage}',
        content
    )
    
    # Add to review history
    review_entry = f"| {today} | {submission.score}/5 | {submission.notes} |"
    
    # Find Review History table and add entry
    if "## 📊 Review History" in content:
        # Add after table header
        content = re.sub(
            r'(## 📊 Review History\n\| Date \| Recall Score \(1-5\) \| Notes \|\n\|[-]+\|[-]+\|[-]+\|)',
            r'\1\n' + review_entry,
            content
        )
    
    # Write updated content
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return {
        "success": True,
        "card_id": submission.card_id,
        "score": submission.score,
        "new_stage": new_stage,
        "next_review": next_date
    }

@app.get("/api/stats", response_model=DashboardStats)
async def get_stats():
    """Get study statistics"""
    cards = get_all_cards()
    today = datetime.now().date()
    
    due_today = len([c for c in cards if c.status == "📅 Due"])
    due_this_week = len([
        c for c in cards 
        if (datetime.strptime(c.next_review, "%Y-%m-%d").date() - today).days <= 7
    ])
    mastered = len([c for c in cards if c.stage == 5])
    
    return DashboardStats(
        total_cards=len(cards),
        due_today=due_today,
        due_this_week=due_this_week,
        mastered=mastered
    )

# HTML Dashboard

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard():
    """Serve the study dashboard HTML"""
    cards = get_all_cards()
    todays = [c for c in cards if c.status == "📅 Due"]
    stats = await get_stats()
    
    html = f"""
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>📚 Active Recall Study System</title>
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }}
            .container {{
                max-width: 1200px;
                margin: 0 auto;
            }}
            h1 {{
                color: white;
                text-align: center;
                margin-bottom: 30px;
                font-size: 2.5rem;
            }}
            .stats-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 20px;
                margin-bottom: 30px;
            }}
            .stat-card {{
                background: white;
                border-radius: 15px;
                padding: 25px;
                text-align: center;
                box-shadow: 0 10px 40px rgba(0,0,0,0.1);
            }}
            .stat-number {{
                font-size: 3rem;
                font-weight: bold;
                color: #667eea;
            }}
            .stat-label {{
                color: #666;
                margin-top: 5px;
            }}
            .section {{
                background: white;
                border-radius: 15px;
                padding: 25px;
                margin-bottom: 20px;
                box-shadow: 0 10px 40px rgba(0,0,0,0.1);
            }}
            .section h2 {{
                color: #333;
                margin-bottom: 20px;
                padding-bottom: 10px;
                border-bottom: 2px solid #667eea;
            }}
            .card-list {{
                display: grid;
                gap: 15px;
            }}
            .card-item {{
                background: #f8f9fa;
                border-radius: 10px;
                padding: 20px;
                border-left: 4px solid #667eea;
                transition: transform 0.2s, box-shadow 0.2s;
            }}
            .card-item:hover {{
                transform: translateY(-2px);
                box-shadow: 0 5px 20px rgba(0,0,0,0.1);
            }}
            .card-title {{
                font-size: 1.2rem;
                font-weight: bold;
                color: #333;
                margin-bottom: 8px;
            }}
            .card-meta {{
                display: flex;
                gap: 15px;
                font-size: 0.9rem;
                color: #666;
                margin-bottom: 10px;
            }}
            .badge {{
                display: inline-block;
                padding: 4px 12px;
                border-radius: 20px;
                font-size: 0.8rem;
                font-weight: bold;
            }}
            .badge-due {{ background: #ff6b6b; color: white; }}
            .badge-soon {{ background: #feca57; color: #333; }}
            .badge-later {{ background: #1dd1a1; color: white; }}
            .btn {{
                display: inline-block;
                padding: 10px 20px;
                background: #667eea;
                color: white;
                text-decoration: none;
                border-radius: 8px;
                font-weight: bold;
                transition: background 0.2s;
            }}
            .btn:hover {{ background: #5a67d8; }}
            .empty-state {{
                text-align: center;
                padding: 40px;
                color: #999;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>📚 Active Recall Study System</h1>
            
            <div class="stats-grid">
                <div class="stat-card">
                    <div class="stat-number">{stats.total_cards}</div>
                    <div class="stat-label">Total Cards</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{stats.due_today}</div>
                    <div class="stat-label">Due Today</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{stats.due_this_week}</div>
                    <div class="stat-label">This Week</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{stats.mastered}</div>
                    <div class="stat-label">Mastered</div>
                </div>
            </div>
            
            <div class="section">
                <h2>📅 Today's Reviews</h2>
                <div class="card-list">
                    {generate_todays_cards_html(todays)}
                </div>
            </div>
            
            <div class="section">
                <h2>📖 All Cards</h2>
                <div class="card-list">
                    {generate_all_cards_html(cards)}
                </div>
            </div>
        </div>
    </body>
    </html>
    """
    return html

def generate_todays_cards_html(cards):
    if not cards:
        return '<div class="empty-state">🎉 No cards due today!</div>'
    
    html = ""
    for card in cards:
        html += f"""
        <div class="card-item">
            <div class="card-title">{card.title}</div>
            <div class="card-meta">
                <span>📅 Created: {card.created}</span>
                <span>🔄 Stage: {card.stage}</span>
                <span class="badge badge-due">Due</span>
            </div>
            <a href="/review/{card.id}" class="btn">Start Review</a>
        </div>
        """
    return html

def generate_all_cards_html(cards):
    if not cards:
        return '<div class="empty-state">No study cards yet.</div>'
    
    html = ""
    badge_class = {"📅 Due": "badge-due", "⏳ Soon": "badge-soon", "✅ Later": "badge-later"}
    
    for card in cards:
        badge = badge_class.get(card.status, "badge-later")
        html += f"""
        <div class="card-item">
            <div class="card-title">{card.title}</div>
            <div class="card-meta">
                <span>📅 Created: {card.created}</span>
                <span>📅 Next: {card.next_review}</span>
                <span>🔄 Stage: {card.stage}</span>
                <span class="badge {badge}">{card.status}</span>
            </div>
            <div style="margin-top: 10px;">
                <a href="/cards/{card.id}" class="btn" style="font-size: 0.85rem;">📄 View Full Card</a>
            </div>
        </div>
        """
    return html

@app.get("/review/{card_id}", response_class=HTMLResponse)
async def review_card(card_id: str):
    """Serve the review interface for a specific card"""
    filepath = os.path.join(REVIEWS_DIR, f"{card_id}.md")
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="Card not found")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract title
    title_match = re.search(r'^# (.+)$', content, re.MULTILINE)
    title = title_match.group(1) if title_match else card_id
    
    # Extract My Summary section
    summary_match = re.search(r'## 📝 My Summary.*?\n(.*?)(?=##|$)', content, re.DOTALL)
    has_summary = summary_match is not None and summary_match.group(1).strip()
    
    # Extract Feynman Answer
    feynman_match = re.search(r'## ✅ Feynman Style Answer.*?\n(.*?)(?=##|$)', content, re.DOTALL)
    feynman = feynman_match.group(1) if feynman_match else "No Feynman answer yet."
    
    html = f"""
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Review: {title}</title>
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: #f5f5f5;
                min-height: 100vh;
                padding: 20px;
            }}
            .container {{
                max-width: 800px;
                margin: 0 auto;
            }}
            h1 {{
                color: #333;
                margin-bottom: 30px;
            }}
            .section {{
                background: white;
                border-radius: 15px;
                padding: 25px;
                margin-bottom: 20px;
                box-shadow: 0 5px 20px rgba(0,0,0,0.1);
            }}
            .section h2 {{
                color: #667eea;
                margin-bottom: 15px;
            }}
            .warning {{
                background: #fff3cd;
                border: 1px solid #ffc107;
                border-radius: 8px;
                padding: 15px;
                margin-bottom: 20px;
            }}
            .btn-group {{
                display: flex;
                gap: 10px;
                flex-wrap: wrap;
                margin-top: 20px;
            }}
            .score-btn {{
                padding: 15px 25px;
                border: none;
                border-radius: 10px;
                font-size: 1.1rem;
                cursor: pointer;
                transition: transform 0.2s;
            }}
            .score-btn:hover {{ transform: scale(1.05); }}
            .score-1 {{ background: #ff6b6b; color: white; }}
            .score-2 {{ background: #ff9f43; color: white; }}
            .score-3 {{ background: #feca57; color: #333; }}
            .score-4 {{ background: #1dd1a1; color: white; }}
            .score-5 {{ background: #5f27cd; color: white; }}
            .back-btn {{
                display: inline-block;
                padding: 10px 20px;
                background: #666;
                color: white;
                text-decoration: none;
                border-radius: 8px;
                margin-bottom: 20px;
            }}
            textarea {{
                width: 100%;
                padding: 15px;
                border: 2px solid #ddd;
                border-radius: 8px;
                font-size: 1rem;
                resize: vertical;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <a href="/dashboard" class="back-btn">← Back to Dashboard</a>
            <h1>📝 {title}</h1>
            
            {f'<div class="warning">⚠️ <strong>Stop!</strong> Fill out "My Summary" section in the markdown file BEFORE checking the answer. Active recall is most effective when you test yourself first.</div>' if not has_summary else ''}
            
            <div class="section">
                <h2>✅ Feynman Style Answer</h2>
                <div>{feynman[:500]}...</div>
                <a href="/cards/{card_id}" target="_blank" class="back-btn" style="margin-top: 15px;">View Full Card</a>
            </div>
            
            <div class="section">
                <h2>🎯 Rate Your Recall</h2>
                <p>How well did you remember the content?</p>
                <form action="/api/reviews/submit" method="post">
                    <input type="hidden" name="card_id" value="{card_id}">
                    <div class="btn-group">
                        <button type="submit" name="score" value="1" class="score-btn score-1">⭐ Complete Blackout</button>
                        <button type="submit" name="score" value="2" class="score-btn score-2">⭐⭐ Poor</button>
                        <button type="submit" name="score" value="3" class="score-btn score-3">⭐⭐⭐ Partial</button>
                        <button type="submit" name="score" value="4" class="score-btn score-4">⭐⭐⭐⭐ Good</button>
                        <button type="submit" name="score" value="5" class="score-btn score-5">⭐⭐⭐⭐⭐ Perfect</button>
                    </div>
                    <br><br>
                    <textarea name="notes" rows="3" placeholder="Optional: Add notes about what you missed or found difficult..."></textarea>
                </form>
            </div>
        </div>
    </body>
    </html>
    """
    return html

@app.post("/api/reviews/submit", response_class=HTMLResponse)
async def submit_review_form(card_id: str = Form(...), score: int = Form(...), notes: str = Form("")):
    """Handle form submission from review page"""
    submission = ReviewSubmission(card_id=card_id, score=score, notes=notes)
    result = await submit_review(submission)
    
    # Get star display
    stars = "⭐" * score
    stage_names = {1: "🆕 1st", 2: "📝 2nd", 3: "🧠 3rd", 4: "💪 4th", 5: "⭐ Mastered"}
    stage_name = stage_names.get(result['new_stage'], f"Stage {result['new_stage']}")
    
    html = f"""
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>✅ Review Submitted</title>
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 20px;
            }}
            .success-card {{
                background: white;
                padding: 50px;
                border-radius: 20px;
                text-align: center;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
                max-width: 500px;
                width: 100%;
                animation: slideIn 0.5s ease-out;
            }}
            @keyframes slideIn {{
                from {{ opacity: 0; transform: translateY(-30px); }}
                to {{ opacity: 1; transform: translateY(0); }}
            }}
            .icon {{
                font-size: 4rem;
                margin-bottom: 20px;
            }}
            h1 {{
                color: #1dd1a1;
                font-size: 2rem;
                margin-bottom: 30px;
            }}
            .result-box {{
                background: #f8f9fa;
                border-radius: 15px;
                padding: 25px;
                margin: 25px 0;
                text-align: left;
            }}
            .result-item {{
                display: flex;
                justify-content: space-between;
                margin: 12px 0;
                font-size: 1.1rem;
            }}
            .result-label {{
                color: #666;
            }}
            .result-value {{
                font-weight: bold;
                color: #333;
            }}
            .stars {{
                font-size: 1.5rem;
            }}
            .btn {{
                display: inline-block;
                margin-top: 25px;
                padding: 15px 35px;
                background: #667eea;
                color: white;
                text-decoration: none;
                border-radius: 10px;
                font-size: 1.1rem;
                font-weight: bold;
                transition: all 0.3s;
                box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
            }}
            .btn:hover {{
                background: #5a67d8;
                transform: translateY(-2px);
                box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5);
            }}
            @media (max-width: 480px) {{
                .success-card {{ padding: 30px 20px; }}
                h1 {{ font-size: 1.5rem; }}
            }}
        </style>
    </head>
    <body>
        <div class="success-card">
            <div class="icon">🎉</div>
            <h1>Review Submitted!</h1>
            
            <div class="result-box">
                <div class="result-item">
                    <span class="result-label">Your Score:</span>
                    <span class="result-value stars">{stars}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Rating:</span>
                    <span class="result-value">{score}/5</span>
                </div>
                <div class="result-item">
                    <span class="result-label">New Stage:</span>
                    <span class="result-value">{stage_name}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Next Review:</span>
                    <span class="result-value">📅 {result['next_review']}</span>
                </div>
            </div>
            
            <a href="/dashboard" class="btn">← Back to Dashboard</a>
        </div>
    </body>
    </html>
    """
    return html

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080, reload=True)

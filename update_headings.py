import re

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# About me header regex
html = re.sub(r' +<div class="about-header">.*?</div> *</div>', 
    '''                <div class="about-header text-center" style="margin-bottom: 2.5rem; width: 100%;">
                    <h2 class="academic-heading magic-text text-center" style="font-size: clamp(2.5rem, 5vw, 3.5rem); margin-bottom: 0; color: #1A1A1A; text-transform: uppercase;">ABOUT ME</h2>
                </div>''', html, flags=re.DOTALL)

# Projects header regex
html = re.sub(r' +<h2 class="dark-project-heading">Projects</h2>.*?<div class="project-underline"></div>',
    '''                    <h2 class="academic-heading magic-text text-center" style="font-size: clamp(2.5rem, 5vw, 3.5rem); margin-bottom: 0; color: #1A1A1A; text-transform: uppercase;">PROJECTS</h2>''', html, flags=re.DOTALL)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)
print("Updated headings explicitly!")

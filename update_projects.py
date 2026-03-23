import re

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

new_projects_html = """        <!-- Premium Interactive Projects Section (Timeline Style) -->
        <section id="projects" class="projects-section" style="padding-top: 5rem; padding-bottom: 5rem;">
            <div class="academic-full-container">
                <div class="academic-heading-container reveal text-center" style="margin-bottom: 4rem; display: flex; flex-direction: column; align-items: center;">
                    <h2 class="dark-project-heading" style="margin-bottom: 0.5rem;">Projects</h2>
                    <div class="project-underline" style="margin: 0 auto; width: 60px; height: 3px; background-color: #1A1A1A;"></div>
                    <p class="section-subtitle" style="font-size: 1.1rem; font-weight: 500; color: #888888; margin-top: 1rem;">A showcase of some of my featured work</p>
                </div>

                <div class="timeline-container">
                    <div class="timeline-line"></div>

                    <!-- Project 1 -->
                    <div class="timeline-item left reveal fade-left">
                        <div class="timeline-marker"></div>
                        <div class="timeline-content horizontal" style="background-color: #FFFFFF; padding: 2rem; border-radius: 12px; display: flex; flex-direction: column; gap: 1rem; box-shadow: 0 10px 30px rgba(0,0,0,0.05); align-items: flex-start;">
                            <div style="width: 100%; border-radius: 8px; overflow: hidden; margin-bottom: 0.5rem;">
                                <img src="https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&q=80&w=800" style="width: 100%; height: 200px; object-fit: cover; border-radius: 8px;" alt="VoltMart E-Commerce">
                            </div>
                            <div class="timeline-text" style="width: 100%;">
                                <h3 class="timeline-title" style="font-size: 1.4rem;">VoltMart E-Commerce Platform</h3>
                                <p class="card-desc" style="font-size: 0.95rem; color: #555555; margin: 0.8rem 0;">Decoupled full-stack e-commerce app featuring RESTful APIs, JWT authentication, and Stripe checkout integration.</p>
                                <div class="tech-stack" style="margin: 1rem 0; display: flex; flex-wrap: wrap; gap: 0.5rem;">
                                    <span class="tech-pill" style="background: rgba(56,189,248,0.1); color: #0284C7; padding: 0.3rem 0.8rem; border-radius: 50px; font-size: 0.8rem; font-weight: 700;">React</span>
                                    <span class="tech-pill" style="background: rgba(56,189,248,0.1); color: #0284C7; padding: 0.3rem 0.8rem; border-radius: 50px; font-size: 0.8rem; font-weight: 700;">Django</span>
                                    <span class="tech-pill" style="background: rgba(56,189,248,0.1); color: #0284C7; padding: 0.3rem 0.8rem; border-radius: 50px; font-size: 0.8rem; font-weight: 700;">PostgreSQL</span>
                                    <span class="tech-pill" style="background: rgba(56,189,248,0.1); color: #0284C7; padding: 0.3rem 0.8rem; border-radius: 50px; font-size: 0.8rem; font-weight: 700;">Stripe</span>
                                </div>
                                <a href="https://github.com/srinu3092/Volt-Mart" target="_blank" class="project-btn magnetic-btn" style="background: #1A1A1A; color: #FFFFFF; padding: 0.6rem 1.4rem; border-radius: 8px; text-decoration: none; font-size: 0.85rem; font-weight: 600; display: inline-flex; align-items: center; gap: 0.5rem; transition: background 0.3s; width: max-content; margin-top: 0.5rem;">
                                    <i class="fa-brands fa-github"></i> Source Code
                                </a>
                            </div>
                        </div>
                    </div>

                    <!-- Project 2 -->
                    <div class="timeline-item right reveal fade-right delay-1">
                        <div class="timeline-marker"></div>
                        <div class="timeline-content horizontal" style="background-color: #FFFFFF; padding: 2rem; border-radius: 12px; display: flex; flex-direction: column; gap: 1rem; box-shadow: 0 10px 30px rgba(0,0,0,0.05); align-items: flex-start;">
                            <div style="width: 100%; border-radius: 8px; overflow: hidden; margin-bottom: 0.5rem;">
                                <img src="https://images.unsplash.com/photo-1504384308090-c894fdcc538d?auto=format&fit=crop&q=80&w=800" style="width: 100%; height: 200px; object-fit: cover; border-radius: 8px;" alt="Smart Expense Tracker">
                            </div>
                            <div class="timeline-text" style="width: 100%;">
                                <h3 class="timeline-title" style="font-size: 1.4rem;">Smart-Expense-Tracker</h3>
                                <p class="card-desc" style="font-size: 0.95rem; color: #555555; margin: 0.8rem 0;">Developed a containerized full-stack expense tracking app using React and Python APIs. Designed multi-container architecture with Docker for complete CI/CD environments. Built RESTful APIs and dynamic dashboards to manage transactions securely.</p>
                                <div class="tech-stack" style="margin: 1rem 0; display: flex; flex-wrap: wrap; gap: 0.5rem;">
                                    <span class="tech-pill" style="background: rgba(56,189,248,0.1); color: #0284C7; padding: 0.3rem 0.8rem; border-radius: 50px; font-size: 0.8rem; font-weight: 700;">React.js</span>
                                    <span class="tech-pill" style="background: rgba(56,189,248,0.1); color: #0284C7; padding: 0.3rem 0.8rem; border-radius: 50px; font-size: 0.8rem; font-weight: 700;">Python</span>
                                    <span class="tech-pill" style="background: rgba(56,189,248,0.1); color: #0284C7; padding: 0.3rem 0.8rem; border-radius: 50px; font-size: 0.8rem; font-weight: 700;">Docker</span>
                                    <span class="tech-pill" style="background: rgba(56,189,248,0.1); color: #0284C7; padding: 0.3rem 0.8rem; border-radius: 50px; font-size: 0.8rem; font-weight: 700;">CI/CD</span>
                                </div>
                                <a href="https://github.com/srinu3092/Smart-Expense-Tracker" target="_blank" class="project-btn magnetic-btn" style="background: #1A1A1A; color: #FFFFFF; padding: 0.6rem 1.4rem; border-radius: 8px; text-decoration: none; font-size: 0.85rem; font-weight: 600; display: inline-flex; align-items: center; gap: 0.5rem; transition: background 0.3s; width: max-content; margin-top: 0.5rem;">
                                    <i class="fa-brands fa-github"></i> Source Code
                                </a>
                            </div>
                        </div>
                    </div>

                    <!-- Project 3 -->
                    <div class="timeline-item left reveal fade-left delay-2">
                        <div class="timeline-marker"></div>
                        <div class="timeline-content horizontal" style="background-color: #FFFFFF; padding: 2rem; border-radius: 12px; display: flex; flex-direction: column; gap: 1rem; box-shadow: 0 10px 30px rgba(0,0,0,0.05); align-items: flex-start;">
                            <div style="width: 100%; border-radius: 8px; overflow: hidden; margin-bottom: 0.5rem;">
                                <img src="https://images.unsplash.com/photo-1606326608606-aa0b62935f2b?auto=format&fit=crop&q=80&w=800" style="width: 100%; height: 200px; object-fit: cover; border-radius: 8px;" alt="Quiz Application">
                            </div>
                            <div class="timeline-text" style="width: 100%;">
                                <h3 class="timeline-title" style="font-size: 1.4rem;">Java Swing Quiz App</h3>
                                <p class="card-desc" style="font-size: 0.95rem; color: #555555; margin: 0.8rem 0;">Designed and developed a fully functional desktop Quiz Application featuring dynamic question loading, timer support, score calculation, and result display with an interactive GUI.</p>
                                <div class="tech-stack" style="margin: 1rem 0; display: flex; flex-wrap: wrap; gap: 0.5rem;">
                                    <span class="tech-pill" style="background: rgba(56,189,248,0.1); color: #0284C7; padding: 0.3rem 0.8rem; border-radius: 50px; font-size: 0.8rem; font-weight: 700;">Java</span>
                                    <span class="tech-pill" style="background: rgba(56,189,248,0.1); color: #0284C7; padding: 0.3rem 0.8rem; border-radius: 50px; font-size: 0.8rem; font-weight: 700;">Swing UI</span>
                                    <span class="tech-pill" style="background: rgba(56,189,248,0.1); color: #0284C7; padding: 0.3rem 0.8rem; border-radius: 50px; font-size: 0.8rem; font-weight: 700;">AWT</span>
                                </div>
                                <a href="https://github.com/Cyril-36/Quiz-Application" target="_blank" class="project-btn magnetic-btn" style="background: #1A1A1A; color: #FFFFFF; padding: 0.6rem 1.4rem; border-radius: 8px; text-decoration: none; font-size: 0.85rem; font-weight: 600; display: inline-flex; align-items: center; gap: 0.5rem; transition: background 0.3s; width: max-content; margin-top: 0.5rem;">
                                    <i class="fa-brands fa-github"></i> Source Code
                                </a>
                            </div>
                        </div>
                    </div>

                </div>
            </div>
        </section>

"""

pattern = re.compile(r"        <!-- Premium Dark Interactive Projects Section -->.*?        (?=<!-- Academic Journey -->)", re.DOTALL)
html = pattern.sub(new_projects_html, html)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)
print("Updated HTML!")

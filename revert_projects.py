import re

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

original_html = """        <!-- Premium Dark Interactive Projects Section -->
        <section id="projects" class="projects-section">
            <div class="centered-container flex-col-center" style="max-width: 1400px; margin: 0 auto; width: 100%;">

                <div class="section-header text-center reveal"
                    style="border: none; padding-bottom: 2rem; display: flex; flex-direction: column; align-items: center; gap: 0.5rem;">
                    <h2 class="dark-project-heading">Projects</h2>
                    <div class="project-underline"></div>
                    <p class="section-subtitle"
                        style="font-size: 1.1rem; font-weight: 500; color: #888888; margin-top: 1rem;">A showcase of
                        some of my featured work</p>
                </div>

                <div class="projects-carousel-container reveal" style="margin-top: 0; width: 100%; max-width: 1200px;">
                    <button class="carousel-btn dark-nav-btn prev-btn magnetic-btn">&lt;</button>

                    <div class="projects-carousel dark-carousel">
                        <!-- Project 1 -->
                        <div class="carousel-item dark-project-card">
                            <div class="card-image-wrap">
                                <img src="https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&q=80&w=800"
                                    class="project-img" alt="VoltMart E-Commerce" />
                                <div class="project-overlay">
                                    <div class="project-overlay-links">
                                        <a href="https://github.com/srinu3092/Volt-Mart" target="_blank"
                                            class="project-btn magnetic-btn primary">Source Code</a>
                                    </div>
                                </div>
                            </div>
                            <div class="dark-card-content">
                                <h3 class="card-title">VoltMart E-Commerce Platform</h3>
                                <p class="card-desc">Decoupled full-stack e-commerce app featuring RESTful APIs, JWT
                                    authentication, and Stripe checkout integration.</p>
                                <div class="tech-stack">
                                    <span class="tech-stack-label">Tech Stack:</span>
                                    <span class="tech-pill">React</span>
                                    <span class="tech-pill">Django</span>
                                    <span class="tech-pill">PostgreSQL</span>
                                    <span class="tech-pill">Stripe</span>
                                </div>
                                <div class="card-action-links" style="margin-top: 1.5rem; display: flex; gap: 1rem;">
                                    <a href="https://github.com/srinu3092/Volt-Mart" target="_blank"
                                        class="project-btn magnetic-btn primary"
                                        style="padding: 0.6rem 1.4rem; font-size: 0.85rem;">
                                        <i class="fa-brands fa-github"></i> Source Code
                                    </a>
                                </div>
                            </div>
                        </div>

                        <!-- Project 2 -->
                        <div class="carousel-item dark-project-card">
                            <div class="card-image-wrap">
                                <img src="https://images.unsplash.com/photo-1504384308090-c894fdcc538d?auto=format&fit=crop&q=80&w=800"
                                    class="project-img" alt="Smart Expense Tracker" />
                                <div class="project-overlay">
                                    <div class="project-overlay-links">
                                        <a href="https://github.com/srinu3092/Smart-Expense-Tracker" target="_blank"
                                            class="project-btn magnetic-btn primary">Source Code</a>
                                    </div>
                                </div>
                            </div>
                            <div class="dark-card-content">
                                <h3 class="card-title" style="font-size: 1.3rem;">Smart-Expense-Tracker</h3>
                                <p class="card-desc" style="font-size: 0.8rem; line-height: 1.4;">Developed a
                                    containerized full-stack expense tracking app using React and Python APIs. Designed
                                    multi-container architecture with Docker for complete CI/CD environments. Built
                                    RESTful APIs and dynamic dashboards to manage transactions securely.</p>
                                <div class="tech-stack" style="margin-top: 0.5rem;">
                                    <span class="tech-pill"
                                        style="padding: 0.2rem 0.6rem; font-size: 0.75rem;">React.js</span>
                                    <span class="tech-pill"
                                        style="padding: 0.2rem 0.6rem; font-size: 0.75rem;">Python</span>
                                    <span class="tech-pill"
                                        style="padding: 0.2rem 0.6rem; font-size: 0.75rem;">Docker</span>
                                    <span class="tech-pill"
                                        style="padding: 0.2rem 0.6rem; font-size: 0.75rem;">CI/CD</span>
                                </div>
                                <div class="card-action-links" style="margin-top: 1rem; display: flex; gap: 1rem;">
                                    <a href="https://github.com/srinu3092/Smart-Expense-Tracker" target="_blank"
                                        class="project-btn magnetic-btn primary"
                                        style="padding: 0.5rem 1rem; font-size: 0.8rem;">
                                        <i class="fa-brands fa-github"></i> Source Code
                                    </a>
                                </div>
                            </div>
                        </div>

                        <!-- Project 3 -->
                        <div class="carousel-item dark-project-card">
                            <div class="card-image-wrap">
                                <img src="https://images.unsplash.com/photo-1606326608606-aa0b62935f2b?auto=format&fit=crop&q=80&w=800"
                                    class="project-img" alt="Quiz Application" />
                                <div class="project-overlay">
                                    <div class="project-overlay-links">
                                        <a href="https://github.com/Cyril-36/Quiz-Application" target="_blank"
                                            class="project-btn magnetic-btn primary">Source Code</a>
                                    </div>
                                </div>
                            </div>
                            <div class="dark-card-content">
                                <h3 class="card-title" style="font-size: 1.3rem;">Java Swing Quiz App</h3>
                                <p class="card-desc" style="font-size: 0.8rem; line-height: 1.4;">Designed and developed
                                    a fully functional desktop Quiz Application featuring dynamic question loading,
                                    timer support, score calculation, and result display with an interactive GUI.</p>
                                <div class="tech-stack" style="margin-top: 0.5rem;">
                                    <span class="tech-pill"
                                        style="padding: 0.2rem 0.6rem; font-size: 0.75rem;">Java</span>
                                    <span class="tech-pill" style="padding: 0.2rem 0.6rem; font-size: 0.75rem;">Swing
                                        UI</span>
                                    <span class="tech-pill"
                                        style="padding: 0.2rem 0.6rem; font-size: 0.75rem;">AWT</span>
                                </div>
                                <div class="card-action-links" style="margin-top: 1rem; display: flex; gap: 1rem;">
                                    <a href="https://github.com/Cyril-36/Quiz-Application" target="_blank"
                                        class="project-btn magnetic-btn primary"
                                        style="padding: 0.5rem 1rem; font-size: 0.8rem;">
                                        <i class="fa-brands fa-github"></i> Source Code
                                    </a>
                                </div>
                            </div>
                        </div>
                    </div>

                    <button class="carousel-btn dark-nav-btn next-btn magnetic-btn">&gt;</button>
                </div>

                <div class="dark-carousel-pagination reveal delay-1">
                    <span class="circle-dot active"></span>
                    <span class="circle-dot"></span>
                    <span class="circle-dot"></span>
                </div>
            </div>
        </section>
"""

# Revert from <!-- Premium Interactive Projects Section (Timeline Style) --> to <!-- Academic Journey -->
pattern = re.compile(r"        <!-- Premium Interactive Projects Section \(Timeline Style\) -->.*?        (?=<!-- Academic Journey -->)", re.DOTALL)
html = pattern.sub(original_html, html)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)
print("Reverted to classic carousel successfully!")

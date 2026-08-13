// Main Portfolio JavaScript File
document.addEventListener('DOMContentLoaded', () => {
  console.log("Portfolio app initialized successfully.");

  // NAV SCROLL EFFECT — switch from transparent to blurred background after leaving hero
  const nav = document.getElementById('floatingNav');
  const hero = document.getElementById('hero');

  const updateNavState = () => {
    if (!nav || !hero) return;

    const shouldBlur = window.scrollY > 20;
    nav.classList.toggle('scrolled', shouldBlur);
  };

  updateNavState();
  window.addEventListener('scroll', updateNavState, { passive: true });
  window.addEventListener('resize', updateNavState);

  // SCROLL SPY — highlight active nav link by visible section
  const sections = document.querySelectorAll('section[id]');
  const navLinks = document.querySelectorAll('.nav-link');

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        navLinks.forEach(link => link.classList.remove('active'));
        const activeLink = document.querySelector(`.nav-link[data-section="${entry.target.id}"]`);
        if (activeLink) activeLink.classList.add('active');
      }
    });
  }, {
    threshold: 0.35,
    rootMargin: `-${nav.offsetHeight}px 0px 0px 0px`
  });

  sections.forEach(section => observer.observe(section));

  // SMOOTH SCROLL — ensure nav anchor clicks scroll smoothly
  navLinks.forEach(link => {
    link.addEventListener('click', (e) => {
      e.preventDefault();
      const targetId = link.getAttribute('href').replace('#', '');
      const target = document.getElementById(targetId);
      if (target) {
        const offset = nav.offsetHeight + 16;
        const top = target.getBoundingClientRect().top + window.scrollY - offset;
        window.scrollTo({ top, behavior: 'smooth' });
      }
    });
  });

  // CONTACT FORM — AJAX submit, no page reload
  const contactForm = document.getElementById('contact-form');
  if (contactForm) {
    contactForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const submitBtn = document.getElementById('contact-submit');
      const successMsg = document.getElementById('contact-success');

      submitBtn.disabled = true;
      submitBtn.textContent = 'Sending...';

      const formData = new FormData(contactForm);
      try {
        const response = await fetch('/contact', { method: 'POST', body: formData });
        const data = await response.json();
        if (data.success) {
          contactForm.reset();
          successMsg.style.display = 'block';
          submitBtn.textContent = 'Send Message';
          submitBtn.disabled = false;
        }
      } catch (err) {
        submitBtn.textContent = 'Send Message';
        submitBtn.disabled = false;
      }
    });
  }

  // Load projects from the API and render into any .project-list container
  const loadProjects = async () => {
    const projectLists = document.querySelectorAll('.project-list');
    if (!projectLists.length) return;

    try {
      const response = await fetch('/api/projects');
      if (!response.ok) throw new Error('Unable to load projects');
      const data = await response.json();
      const projects = data.projects || [];

      projectLists.forEach((list) => {
        list.innerHTML = '';
        projects.forEach((project) => {
          const article = document.createElement('article');
          article.className = 'project-card flex flex-col bg-transparent p-0';
          article.innerHTML = `
            <h3 class="text-[1.35rem] font-bold mb-3 text-[#f8fafc] break-words overflow-wrap-anywhere">${project.title}</h3>
            <p class="flex-1 text-[0.95rem] mb-6 text-[#94a3b8]">${project.description}</p>
            ${project.technologies ? `<div class="project-tech flex flex-wrap gap-2 mb-[1.25rem]">${project.technologies.map((tech) => `<span class="text-[0.75rem] font-semibold px-[0.6rem] py-[0.25rem] rounded-md bg-[rgba(99,102,241,0.15)] text-[#06b6d4]">${tech}</span>`).join('')}</div>` : ''}
            ${project.demo_url || project.source_url ? `<div class="project-links flex gap-4 flex-wrap">${project.demo_url ? `<a href="${project.demo_url}" target="_blank" rel="noreferrer" class="text-[#06b6d4] font-semibold hover:text-[#3b82f6] transition-colors duration-200">Live Demo</a>` : ''}${project.source_url ? `<a href="${project.source_url}" target="_blank" rel="noreferrer" class="text-[#06b6d4] font-semibold hover:text-[#3b82f6] transition-colors duration-200">Source</a>` : ''}</div>` : ''}
          `;
          list.appendChild(article);
        });
      });
    } catch (err) {
      console.error(err);
    }
  };

  loadProjects();
});
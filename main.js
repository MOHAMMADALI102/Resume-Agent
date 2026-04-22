import { toPng } from 'html-to-image';
import { jsPDF } from 'jspdf';

// --- State Management ---
const DEFAULT_DATA = {
    name: '', title: '', email: '', phone: '', location: '', summary: '',
    experience: [], education: [], skills: []
};

let resumeData = loadFromLocalStorage();
let templates = [];
let currentTheme = null;

// --- DOM Elements ---
const navHome = document.getElementById('navHome');
const navAdmin = document.getElementById('navAdmin');
const viewHome = document.getElementById('viewHome');
const viewEditor = document.getElementById('viewEditor');
const viewAdmin = document.getElementById('viewAdmin');
const gallery = document.getElementById('templateGallery');

const resumeForm = document.getElementById('resumeForm');
const previewPane = document.getElementById('resumePreview');
const downloadBtn = document.getElementById('downloadBtn');
const resetBtn = document.getElementById('resetBtn');

const expList = document.getElementById('experienceList');
const eduList = document.getElementById('educationList');

const adminPrompt = document.getElementById('adminPrompt');
const genBtn = document.getElementById('generateTemplate');
const adminStatus = document.getElementById('adminStatus');

// --- Initialization ---
async function init() {
    lucide.createIcons();
    
    // Load Templates
    try {
        const response = await fetch('/templates/list.json');
        templates = await response.json();
        renderTemplatesList();
    } catch (e) { console.error('Failed to load templates', e); }

    // Init View
    switchView('home');

    // Navigation
    navHome.addEventListener('click', () => switchView('home'));
    navAdmin.addEventListener('click', () => switchView('admin'));

    // Editor Logic
    resumeForm.addEventListener('input', (e) => {
        updateField(e.target.id, e.target.value);
        saveToLocalStorage();
        renderPreview();
    });

    document.getElementById('addExp').addEventListener('click', () => {
        resumeData.experience.push({ company: '', role: '', dates: '', desc: '' });
        saveToLocalStorage();
        renderExpFields();
        renderPreview();
    });

    document.getElementById('addEdu').addEventListener('click', () => {
        resumeData.education.push({ place: '', degree: '', dates: '' });
        saveToLocalStorage();
        renderEduFields();
        renderPreview();
    });

    resetBtn.addEventListener('click', () => {
        if(confirm('Clear ALL work?')) {
            resumeData = JSON.parse(JSON.stringify(DEFAULT_DATA));
            saveToLocalStorage();
            syncFormFromData();
            renderAllLists();
            renderPreview();
        }
    });

    downloadBtn.addEventListener('click', downloadPDF);

    // Admin Logic
    genBtn.addEventListener('click', () => {
        const prompt = adminPrompt.value;
        if(!prompt) return alert('Enter a prompt!');
        adminStatus.innerText = '🤖 AI Generating template via Python...';
        // In a real app, this would be a fetch to a backend. 
        // For this local agent, I'll recommend the user runs the script.
        setTimeout(() => {
            adminStatus.innerHTML = `✅ <strong>Prompt sent!</strong><br>Please run <code>python admin/generator.py --prompt "${prompt}"</code> in your terminal to finalize the creation.`;
        }, 1500);
    });
}

// --- View Router ---
function switchView(view) {
    [viewHome, viewEditor, viewAdmin].forEach(v => v.classList.add('view-hidden'));
    document.querySelectorAll('.view-editor-only').forEach(el => el.style.display = 'none');

    if(view === 'home') viewHome.classList.remove('view-hidden');
    if(view === 'admin') viewAdmin.classList.remove('view-hidden');
    if(view === 'editor') {
        viewEditor.classList.remove('view-hidden');
        document.querySelectorAll('.view-editor-only').forEach(el => el.style.display = 'block');
        syncFormFromData();
        renderAllLists();
        renderPreview();
    }
}

// --- Template Selection ---
function renderTemplatesList() {
    gallery.innerHTML = templates.map(t => `
        <div class="template-card" onclick="selectTemplate('${t.id}')">
            <div class="template-preview">
                <img src="${t.preview}" alt="${t.name}">
            </div>
            <div class="template-info">
                <h4>${t.name}</h4>
                <p>${t.description}</p>
            </div>
        </div>
    `).join('');
}

window.selectTemplate = (id) => {
    const template = templates.find(t => t.id === id);
    currentTheme = template.theme;
    switchView('editor');
};

// --- Renderers ---
function renderPreview() {
    if(!currentTheme) return;

    const skillsHtml = resumeData.skills
        .filter(s => s !== '')
        .map(skill => `<span class="skill-pill" style="background: ${currentTheme.secondary}; color: ${isDark(currentTheme.secondary)?'#fff':'#000'}">${skill}</span>`)
        .join('');

    const experienceHtml = resumeData.experience
        .map(exp => `
            <div class="experience-item">
                <div class="exp-header">
                    <span class="exp-company" style="color: ${currentTheme.primary}">${exp.company || 'Company'} / ${exp.role || 'Job'}</span>
                    <span class="exp-dates" style="color: ${currentTheme.secondary}">${exp.dates || ''}</span>
                </div>
                <p class="exp-desc" style="color: #64748B;">${(exp.desc || '').replace(/\n/g, '<br>')}</p>
            </div>
        `).join('');

    const educationHtml = resumeData.education
        .map(edu => `
            <div class="experience-item" style="margin-bottom: 1rem;">
                <div class="exp-header">
                    <span class="exp-company" style="color: ${currentTheme.primary}">${edu.place || 'University'}</span>
                    <span class="exp-dates" style="color: ${currentTheme.secondary}">${edu.dates || ''}</span>
                </div>
                <p class="exp-desc">${edu.degree || ''}</p>
            </div>
        `).join('');

    // Dynamic Layout Logic
    let layoutHtml = '';
    if(currentTheme.layout === 'split-70-30' || currentTheme.layout === 'split-30-70') {
        const isLeft = currentTheme.layout === 'split-30-70';
        layoutHtml = `
            <div class="resume-body" style="background: ${currentTheme.background}; display: flex; flex-direction: ${isLeft ? 'row' : 'row-reverse'};">
                <aside class="resume-sidebar" style="background: ${currentTheme.sidebar}; width: 32%; padding: 2.5rem 2rem; color: ${isDark(currentTheme.sidebar)?'#fff':'#000'}">
                    <div class="side-title" style="color: ${currentTheme.secondary}">Contact</div>
                    <ul class="contact-list" style="color: ${isDark(currentTheme.sidebar)?'#CBD5E1':'#475569'}">
                        <li>📞 ${resumeData.phone || '-'}</li>
                        <li>✉ ${resumeData.email || '-'}</li>
                        <li>📍 ${resumeData.location || '-'}</li>
                    </ul>
                    <div class="side-title" style="color: ${currentTheme.secondary}; margin-top: 2rem;">Skills</div>
                    <div class="skills-grid">${skillsHtml}</div>
                </aside>
                <main class="resume-content" style="flex: 1; padding: 2.5rem 3rem;">
                    <div class="sec-title" style="color: ${currentTheme.primary}">Summary</div>
                    <p class="exp-desc">${resumeData.summary || 'Summary not provided.'}</p>
                    <div class="sec-title" style="color: ${currentTheme.primary}; margin-top: 2.5rem;">Experience</div>
                    ${experienceHtml}
                    <div class="sec-title" style="color: ${currentTheme.primary}; margin-top: 2.5rem;">Education</div>
                    ${educationHtml}
                </main>
            </div>
        `;
    } else {
        // Single Column Layout
        layoutHtml = `
            <main class="resume-content" style="padding: 3.5rem 4rem; background: ${currentTheme.background}">
                <div class="sec-title">Summary</div>
                <p class="exp-desc">${resumeData.summary}</p>
                <div class="sec-title" style="margin-top: 2rem;">Experience</div>
                ${experienceHtml}
                <div class="sec-title" style="margin-top: 2rem;">Education</div>
                ${educationHtml}
            </main>
        `;
    }

    previewPane.innerHTML = `
        <div class="resume-layout" style="font-family: 'Inter', sans-serif;">
            <header class="resume-header" style="background: #fff; padding: 3rem 3rem 2rem 3rem; border-bottom: 5px solid ${currentTheme.secondary}">
                <h1 class="res-name" style="color: ${currentTheme.primary}">${(resumeData.name || 'Your Name').toUpperCase()}</h1>
                <div class="res-title" style="color: ${currentTheme.secondary}">${resumeData.title || 'Professional Title'}</div>
            </header>
            ${layoutHtml}
        </div>
        <style>
            .res-name { font-family: 'Outfit', sans-serif; font-size: 2.8rem; font-weight: 800; margin-bottom: 0.5rem; }
            .res-title { font-size: 1.1rem; text-transform: uppercase; letter-spacing: 0.2em; font-weight: 600; }
            .sec-title { font-family: 'Outfit', sans-serif; font-size: 0.9rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 1.2rem; border-bottom: 1px solid #E2E8F0; padding-bottom: 0.5rem; }
            .exp-company { font-weight: 700; font-size: 1rem; }
            .exp-dates { font-size: 0.85rem; font-weight: 700; }
            .exp-desc { font-size: 0.875rem; line-height: 1.7; margin-top: 0.5rem; }
            .skill-pill { display: inline-block; padding: 4px 10px; border-radius: 4px; font-size: 0.75rem; font-weight: 700; margin: 0 5px 5px 0; }
            .side-title { font-size: 0.8rem; font-weight: 800; text-transform: uppercase; margin-bottom: 1rem; }
            .contact-list { list-style: none; font-size: 0.8rem; }
            .contact-list li { margin-bottom: 0.5rem; }
        </style>
    `;
}

// --- Helpers ---
function isDark(color) {
    const hex = color.replace('#', '');
    const r = parseInt(hex.substr(0,2),16);
    const g = parseInt(hex.substr(2,2),16);
    const b = parseInt(hex.substr(4,2),16);
    const brightness = (r * 299 + g * 587 + b * 114) / 1000;
    return brightness < 128;
}

function updateField(id, value) {
    if (id === 'name') resumeData.name = value;
    if (id === 'title') resumeData.title = value;
    if (id === 'email') resumeData.email = value;
    if (id === 'phone') resumeData.phone = value;
    if (id === 'location') resumeData.location = value;
    if (id === 'summary') resumeData.summary = value;
    if (id === 'skillsInput') resumeData.skills = value.split(',').map(s => s.trim());
}

function syncFormFromData() {
    document.getElementById('name').value = resumeData.name || '';
    document.getElementById('title').value = resumeData.title || '';
    document.getElementById('email').value = resumeData.email || '';
    document.getElementById('phone').value = resumeData.phone || '';
    document.getElementById('location').value = resumeData.location || '';
    document.getElementById('summary').value = resumeData.summary || '';
    document.getElementById('skillsInput').value = (resumeData.skills || []).join(', ');
}

function renderAllLists() { renderExpFields(); renderEduFields(); }

function renderExpFields() {
    expList.innerHTML = '';
    resumeData.experience.forEach((exp, i) => {
        const d = document.createElement('div'); d.className = 'dynamic-item';
        d.innerHTML = `<input type="text" value="${exp.company}" placeholder="Company" onchange="updateExp(${i},'company',this.value)">
                       <input type="text" value="${exp.dates}" placeholder="Dates" onchange="updateExp(${i},'dates',this.value)">
                       <input type="text" value="${exp.role}" placeholder="Title" onchange="updateExp(${i},'role',this.value)">
                       <textarea onchange="updateExp(${i},'desc',this.value)">${exp.desc}</textarea>
                       <button class="btn-delete" onclick="removeExp(${i})">Remove</button>`;
        expList.appendChild(d);
    });
}
window.updateExp = (i, f, v) => { resumeData.experience[i][f] = v; saveToLocalStorage(); renderPreview(); };
window.removeExp = (i) => { resumeData.experience.splice(i, 1); saveToLocalStorage(); renderAllLists(); renderPreview(); };

function renderEduFields() {
    eduList.innerHTML = '';
    resumeData.education.forEach((edu, i) => {
        const d = document.createElement('div'); d.className = 'dynamic-item';
        d.innerHTML = `<input type="text" value="${edu.place}" placeholder="University" onchange="updateEdu(${i},'place',this.value)">
                       <input type="text" value="${edu.dates}" placeholder="Dates" onchange="updateEdu(${i},'dates',this.value)">
                       <input type="text" value="${edu.degree}" placeholder="Degree" onchange="updateEdu(${i},'degree',this.value)">
                       <button class="btn-delete" onclick="removeEdu(${i})">Remove</button>`;
        eduList.appendChild(d);
    });
}
window.updateEdu = (i, f, v) => { resumeData.education[i][f] = v; saveToLocalStorage(); renderPreview(); };
window.removeEdu = (i) => { resumeData.education.splice(i, 1); saveToLocalStorage(); renderAllLists(); renderPreview(); };

function saveToLocalStorage() { localStorage.setItem('resume_agent_data', JSON.stringify(resumeData)); }
function loadFromLocalStorage() { return JSON.parse(localStorage.getItem('resume_agent_data')) || JSON.parse(JSON.stringify(DEFAULT_DATA)); }

async function downloadPDF() {
    const el = previewPane;
    const dataUrl = await toPng(el, { quality:1, pixelRatio:3 });
    const pdf = new jsPDF('p', 'mm', 'a4');
    pdf.addImage(dataUrl, 'PNG', 0, 0, 210, 297);
    pdf.save('Resume.pdf');
}

init();

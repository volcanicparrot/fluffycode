import catalog from '../../curriculum/data/catalog.json';
import { previewDocument, runBrowserScript } from './browser-runner';
import { createWorkspace, getLanguage } from './languages';
import { runPythonMini } from './python-mini';
import './learn.css';

interface Reading {
    source_url: string;
    selector: string;
    coverage: string;
}

interface Case {
    id: string;
    input?: unknown;
    expected?: unknown;
    scenario?: string;
    method?: string;
}

interface Lesson {
    id: string;
    order: number;
    title: string;
    estimated_minutes: number;
    objective: string;
    instruction: string;
    reading_assignments: Reading[];
    retrieval: { question: string; expected_answer: string };
    practice: { kind: string; prompt: string; cases: Case[]; evaluation: string };
    completion: string;
}

interface Checkpoint {
    id: string;
    kind: string;
    question: string;
    answer: string;
    points: number;
}

interface Project {
    id: string;
    title: string;
    brief: string;
    acceptance_cases: Case[];
    deliverables: string[];
    critical_constraints: string[];
    rubric: { criterion: string; points: number }[];
    evaluation_status: string;
    manual_review_requirements: string[];
}

interface Milestone {
    id: string;
    order: number;
    title: string;
    skills: string[];
    teaching_note: string;
    lessons: Lesson[];
    checkpoint: Checkpoint[];
    project: Project;
}

interface Course {
    id: string;
    title: string;
    language_kind: string;
    toolchain_target: string;
    preparation: string;
    caution?: string;
    coverage_tier: string;
    release_readiness: string;
    source_coverage_note: string;
    first_example?: string | null;
    milestones: Milestone[];
}

interface CourseSummary {
    id: string;
    title: string;
    toolchain_target: string;
}

interface LearnerState {
    version: 1;
    completedLessons: string[];
    completedProjects: string[];
    checkpointMarks: Record<string, 'got-it' | 'revisit'>;
    codeDrafts: Record<string, string>;
    stdinDrafts: Record<string, string>;
    projectNotes: Record<string, string>;
    projectChecks: Record<string, string[]>;
}

type Route =
    | { page: 'home' }
    | { page: 'progress' }
    | { page: 'course'; course: Course }
    | { page: 'lesson'; course: Course; milestone: Milestone; lesson: Lesson }
    | { page: 'checkpoint'; course: Course; milestone: Milestone }
    | { page: 'project'; course: Course; milestone: Milestone };

const courseModules = import.meta.glob<Course>('../../curriculum/data/courses/*.json', {
    eager: true,
    import: 'default',
});
const courses: Course[] = (catalog.courses as CourseSummary[]).map(summary => {
    const course = courseModules[`../../curriculum/data/courses/${summary.id}.json`];
    if (!course) throw new Error(`Missing course data for ${summary.id}.`);
    return course;
});
function requiredElement<T extends HTMLElement>(selector: string): T {
    const element = document.querySelector<T>(selector);
    if (!element) throw new Error(`The learning app page is missing ${selector}.`);
    return element;
}
const content = requiredElement<HTMLElement>('#content');
const courseList = requiredElement<HTMLElement>('#course-list');
const courseSearch = requiredElement<HTMLInputElement>('#course-search');
const notice = requiredElement<HTMLElement>('#notice');
const saveState = requiredElement<HTMLElement>('#save-state');

const defaultState = (): LearnerState => ({
    version: 1,
    completedLessons: [],
    completedProjects: [],
    checkpointMarks: {},
    codeDrafts: {},
    stdinDrafts: {},
    projectNotes: {},
    projectChecks: {},
});

function stringRecord(value: unknown): Record<string, string> {
    if (!value || typeof value !== 'object' || Array.isArray(value)) return {};
    return Object.fromEntries(Object.entries(value).filter((entry): entry is [string, string] => typeof entry[1] === 'string'));
}

let state = defaultState();
let persistenceAvailable = true;
let noticeTimer = 0;
let saveTimer = 0;
let runController: AbortController | undefined;
const revealed = new Set<string>();
const syncedEditors = new WeakSet<HTMLTextAreaElement>();

function escapeHtml(value: unknown): string {
    return String(value ?? '').replace(/[&<>"']/g, character => ({
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#39;',
    })[character] ?? character);
}

function showNotice(message: string): void {
    notice.textContent = message;
    notice.hidden = false;
    window.clearTimeout(noticeTimer);
    noticeTimer = window.setTimeout(() => { notice.hidden = true; }, 4200);
}

function updateSaveState(message: string): void {
    saveState.textContent = message;
    saveState.setAttribute('aria-label', message);
}

function loadState(): void {
    try {
        const raw = localStorage.getItem('fluffycode:learn:v1');
        if (!raw) return;
        const parsed: unknown = JSON.parse(raw);
        if (!parsed || typeof parsed !== 'object' || (parsed as LearnerState).version !== 1) {
            throw new Error('Saved progress has an unsupported format.');
        }
        const value = parsed as Partial<LearnerState>;
        state = {
            version: 1,
            completedLessons: Array.isArray(value.completedLessons) ? value.completedLessons.filter(id => typeof id === 'string') : [],
            completedProjects: Array.isArray(value.completedProjects) ? value.completedProjects.filter(id => typeof id === 'string') : [],
            checkpointMarks: value.checkpointMarks && typeof value.checkpointMarks === 'object'
                ? Object.fromEntries(Object.entries(value.checkpointMarks).filter((entry): entry is [string, 'got-it' | 'revisit'] => entry[1] === 'got-it' || entry[1] === 'revisit'))
                : {},
            codeDrafts: stringRecord(value.codeDrafts),
            stdinDrafts: stringRecord(value.stdinDrafts),
            projectNotes: stringRecord(value.projectNotes),
            projectChecks: value.projectChecks && typeof value.projectChecks === 'object'
                ? Object.fromEntries(Object.entries(value.projectChecks).filter((entry): entry is [string, string[]] => Array.isArray(entry[1]) && entry[1].every(item => typeof item === 'string')))
                : {},
        };
    } catch (error) {
        persistenceAvailable = false;
        updateSaveState('Local saving unavailable');
        showNotice(`Progress could not be loaded or saved: ${error instanceof Error ? error.message : String(error)}. You can keep learning in this tab, but progress will not persist.`);
    }
}

function saveStateNow(): void {
    window.clearTimeout(saveTimer);
    saveTimer = 0;
    if (!persistenceAvailable) return;
    try {
        localStorage.setItem('fluffycode:learn:v1', JSON.stringify(state));
        updateSaveState('Progress saved on this device');
    } catch (error) {
        persistenceAvailable = false;
        updateSaveState('Local saving unavailable');
        showNotice(`Progress could not be saved: ${error instanceof Error ? error.message : String(error)}. You can continue in this tab, but later changes will not persist.`);
    }
}

function scheduleSaveState(): void {
    window.clearTimeout(saveTimer);
    saveTimer = window.setTimeout(saveStateNow, 180);
}

function minutesFor(course: Course): number {
    return course.milestones.flatMap(unit => unit.lessons).reduce((total, lesson) => total + lesson.estimated_minutes, 0);
}

function formatMinutes(minutes: number): string {
    const hours = Math.floor(minutes / 60);
    const rest = minutes % 60;
    if (!hours) return `${rest} min`;
    return rest ? `${hours}h ${rest}m` : `${hours}h`;
}

function completedCount(course: Course): number {
    return course.milestones.flatMap(unit => unit.lessons)
        .filter(lesson => state.completedLessons.includes(lesson.id)).length;
}

function courseProgress(course: Course): number {
    const total = course.milestones.reduce((count, unit) => count + unit.lessons.length, 0);
    return total ? Math.round(completedCount(course) / total * 100) : 0;
}

function findCourse(id: string | undefined): Course | undefined {
    return courses.find(course => course.id === id);
}

function parseRoute(): Route {
    const [page = 'home', courseId, recordId] = location.hash.replace(/^#\/?/, '').split('/');
    if (page === 'progress') return { page: 'progress' };
    if (page === 'course' || page === 'lesson' || page === 'checkpoint' || page === 'project') {
        const course = findCourse(courseId);
        if (course) {
            if (page === 'course') return { page, course };
            const milestone = course.milestones.find(unit =>
                unit.id === recordId || unit.lessons.some(lesson => lesson.id === recordId)
                || unit.project.id === recordId,
            );
            if (milestone && page === 'lesson') {
                const lesson = milestone.lessons.find(value => value.id === recordId);
                if (lesson) return { page, course, milestone, lesson };
            }
            if (milestone && page === 'checkpoint') return { page, course, milestone };
            if (milestone && page === 'project') return { page, course, milestone };
        }
    }
    return { page: 'home' };
}

function renderCourseNav(): void {
    const current = parseRoute();
    const selectedId = current.page === 'home' || current.page === 'progress' ? '' : current.course.id;
    const query = courseSearch.value.trim().toLowerCase();
    const visible = courses.filter(course => course.title.toLowerCase().includes(query) || course.id.includes(query));
    const count = document.querySelector<HTMLElement>('#course-count');
    if (count) count.textContent = `${visible.length} / ${courses.length}`;
    courseList.innerHTML = visible.map(course => `
        <a class="course-nav-item" href="#/course/${escapeHtml(course.id)}" ${selectedId === course.id ? 'aria-current="page"' : ''}>
            <span>${escapeHtml(course.title)}</span><small>${courseProgress(course)}%</small>
        </a>`).join('') || '<div class="empty-state">No matching courses.</div>';
}

function setCurrentNav(page: string): void {
    document.querySelectorAll<HTMLElement>('.top-links a[data-nav]').forEach(link => {
        if (link.dataset.nav === page) link.setAttribute('aria-current', 'page');
        else link.removeAttribute('aria-current');
    });
}

function setPage(markup: string): void {
    content.innerHTML = markup;
}

function renderHome(): void {
    setCurrentNav('home');
    const totalMinutes = courses.reduce((total, course) => total + minutesFor(course), 0);
    const started = courses.filter(course => completedCount(course) > 0).length;
    const query = courseSearch.value.trim().toLowerCase();
    const visibleCourses = courses.filter(course => course.title.toLowerCase().includes(query) || course.id.includes(query));
    const cards = visibleCourses.map(course => {
        const progress = courseProgress(course);
        const lessons = course.milestones.reduce((total, unit) => total + unit.lessons.length, 0);
        return `
            <a class="course-card" href="#/course/${escapeHtml(course.id)}">
                <div class="course-card-top"><span class="tag">${escapeHtml(course.language_kind)}</span><span class="course-meta">${formatMinutes(minutesFor(course))}</span></div>
                <h3>${escapeHtml(course.title)}</h3>
                <p>${escapeHtml(course.toolchain_target)} · ${lessons} lessons · 8 milestones</p>
                <div class="course-progress"><div class="progress-track" aria-label="${progress}% complete"><span style="width:${progress}%"></span></div></div>
            </a>`;
    }).join('');
    setPage(`
        <section class="hero">
            <div class="eyebrow">A place to get better at code</div>
            <h1>Learn by building.<br>One small step at a time.</h1>
            <p>Complete written paths for ${courses.length} languages: focused lessons, linked readings, practice prompts, checkpoints, projects, and a small code sandbox where a browser runtime is available.</p>
            <div class="hero-actions"><a class="primary-button" href="#/course/${escapeHtml(courses[0].id)}">Start learning <span aria-hidden="true">→</span></a><a class="secondary-button" href="#/progress">View your progress</a></div>
        </section>
        <div class="section-title"><div><h2>Your learning paths</h2><p>Choose a course and pick up where you left off.</p></div><span class="course-meta">${courses.length} LANGUAGES</span></div>
        <section class="course-grid" aria-label="Available courses">${cards || '<div class="empty-state">No courses match that search.</div>'}</section>
        <div class="section-title"><div><h2>Built for real learning</h2><p>Use the source, then make and explain something yourself.</p></div></div>
        <section class="course-grid">
            <article class="course-card"><span class="eyebrow">COMPLETE PATHS</span><h3>${courses.length} courses, one place</h3><p>Every course is organized into 8 milestones with 24 lessons and checkpoints.</p><div class="course-meta">${formatMinutes(totalMinutes)} across all courses</div></article>
            <article class="course-card"><span class="eyebrow">YOUR PACE</span><h3>Pick up any time</h3><p>Your lesson completion and drafts are stored locally on this device.</p><div class="course-meta">${started} courses started</div></article>
            <article class="course-card"><span class="eyebrow">HONEST RUNTIMES</span><h3>Practice in a small sandbox</h3><p>JavaScript, HTML/CSS and a limited Python subset run locally in your browser. Other runtimes, including TypeScript, are labeled clearly.</p><div class="course-meta">No code is uploaded</div></article>
        </section>`);
}

function renderCourse(course: Course): void {
    setCurrentNav('home');
    const progress = courseProgress(course);
    const lessons = course.milestones.flatMap(unit => unit.lessons);
    const continueLesson = lessons.find(lesson => !state.completedLessons.includes(lesson.id)) ?? lessons.at(-1);
    const milestones = course.milestones.map(unit => {
        const unitDone = unit.lessons.filter(lesson => state.completedLessons.includes(lesson.id)).length;
        const checkpointDone = unit.checkpoint.filter(question => state.checkpointMarks[question.id] === 'got-it').length;
        return `
            <section class="milestone-card">
                <div class="milestone-heading">
                    <span class="milestone-number">${String(unit.order).padStart(2, '0')}</span>
                    <div class="milestone-title"><div><h2>${escapeHtml(unit.title)}</h2><p>${escapeHtml(unit.skills.join(' · '))}</p></div></div>
                    <span class="milestone-status">${unitDone}/${unit.lessons.length} lessons</span>
                </div>
                <div class="lesson-list">${unit.lessons.map(lesson => {
                    const done = state.completedLessons.includes(lesson.id);
                    return `<a class="lesson-row" href="#/lesson/${escapeHtml(course.id)}/${escapeHtml(lesson.id)}"><span class="lesson-state ${done ? 'complete' : ''}" aria-label="${done ? 'Completed' : 'Not completed'}">${done ? '✓' : lesson.order}</span><span class="lesson-copy"><strong>${escapeHtml(lesson.title)}</strong><small>${escapeHtml(lesson.objective)}</small></span><span class="lesson-time">${lesson.estimated_minutes}m</span></a>`;
                }).join('')}</div>
                <div class="milestone-actions">
                    <a class="quiet-button" href="#/checkpoint/${escapeHtml(course.id)}/${escapeHtml(unit.id)}">Checkpoint · ${checkpointDone}/${unit.checkpoint.length} self-checks</a>
                    <a class="quiet-button" href="#/project/${escapeHtml(course.id)}/${escapeHtml(unit.id)}">Project · ${escapeHtml(unit.project.title)}</a>
                </div>
            </section>`;
    }).join('');
    setPage(`
        <header class="course-header">
            <div class="eyebrow">${escapeHtml(course.language_kind)} · learning path</div>
            <h1>${escapeHtml(course.title)}</h1>
            <p>${escapeHtml(course.source_coverage_note)}</p>
            <div class="course-stats"><span class="tag">${escapeHtml(course.toolchain_target)}</span><span class="tag">${formatMinutes(minutesFor(course))} estimated</span><span class="tag">${progress}% complete</span><span class="tag">${escapeHtml(course.preparation)} preparation</span></div>
            ${course.caution ? `<div class="status-note">${escapeHtml(course.caution)}</div>` : ''}
            <div class="status-note">This is an independent learning path. Course runtime compatibility has not been verified. Readings link to their original sources; lesson completion and quiz answers are self-reported.</div>
        </header>
        <div class="section-title"><div><h2>Milestones</h2><p>Eight units · three lessons, a checkpoint, and a project in each</p></div>${continueLesson ? `<a class="quiet-button" href="#/lesson/${escapeHtml(course.id)}/${escapeHtml(continueLesson.id)}">Continue →</a>` : ''}</div>
        <section class="milestone-list">${milestones}</section>`);
}

function readingCards(readings: Reading[]): string {
    if (!readings.length) return '<p>No reading links are listed for this lesson. Use its instruction and practice as the learning material.</p>';
    return `<ul class="reading-list">${readings.map(reading => {
        let url = '';
        try {
            const parsed = new URL(reading.source_url);
            if (parsed.protocol === 'https:') url = parsed.href;
        } catch { /* Invalid source URLs are not turned into links. */ }
        const title = reading.selector || reading.source_url;
        return `<li>${url ? `<a href="${escapeHtml(url)}" target="_blank" rel="noopener noreferrer">` : '<div>'}<strong>${escapeHtml(title)}</strong><span>${escapeHtml(reading.coverage)}</span>${url ? '</a>' : '</div>'}</li>`;
    }).join('')}</ul>`;
}

function formatCase(value: unknown): string {
    if (value === undefined) return 'No structured fixture.';
    return typeof value === 'string' ? value : JSON.stringify(value, null, 2);
}

function caseCards(cases: Case[]): string {
    if (!cases.length) return '';
    return `<ul class="practice-cases">${cases.map((item, index) => `
        <li><details><summary>Practice case ${index + 1}${item.scenario ? ` · ${escapeHtml(item.scenario)}` : ''}</summary>
            <pre>Input\n${escapeHtml(formatCase(item.input))}\n\nExpected observation\n${escapeHtml(formatCase(item.expected))}${item.method ? `\n\nMethod\n${escapeHtml(item.method)}` : ''}</pre>
        </details></li>`).join('')}</ul>`;
}

function runtimeDescription(languageId: string): { enabled: boolean; text: string; button: string } {
    if (languageId === 'javascript') return { enabled: true, text: 'Runs as a browser JavaScript script in a disposable, network-disabled worker. Node.js, DOM access and external packages are not available.', button: 'Run JavaScript' };
    if (languageId === 'typescript') return { enabled: false, text: 'This course includes a TypeScript editor and lessons, but TypeScript execution is not available in the lightweight public sandbox. Use a local TypeScript toolchain to check and run programs.', button: '' };
    if (languageId === 'python') return { enabled: true, text: 'Limited Python practice: variable assignments, arithmetic, print(...) and simple f-strings. Loops, functions, imports and input() are not implemented.', button: 'Run Python subset' };
    if (languageId === 'html' || languageId === 'css') return { enabled: true, text: 'Renders a text-only HTML/CSS preview in a restricted frame. Scripts, forms, external resources and navigation are disabled.', button: 'Update preview' };
    return { enabled: false, text: 'This language’s course runtime is not available on the public website. Use your own local toolchain; this site will not claim to compile or run it.', button: '' };
}

function defaultLessonCode(course: Course, lesson: Lesson): string {
    const key = `lesson:${lesson.id}`;
    if (Object.hasOwn(state.codeDrafts, key)) return state.codeDrafts[key];
    if (lesson.order === 1 && course.first_example) return course.first_example;
    return createWorkspace(course.id).files[0].content;
}

function codeEditor(course: Course, lesson: Lesson, projectMode = false): string {
    const runtime = runtimeDescription(course.id);
    const draftKey = projectMode ? `project:${lesson.id}` : `lesson:${lesson.id}`;
    const code = projectMode
        ? state.codeDrafts[draftKey] ?? (course.first_example || createWorkspace(course.id).files[0].content)
        : defaultLessonCode(course, lesson);
    const action = runtime.enabled ? `<button class="primary-button" type="button" data-action="run-code" data-language="${escapeHtml(course.id)}" data-draft="${escapeHtml(draftKey)}">${escapeHtml(runtime.button)}</button>` : '';
    const useCourseExampleOnReset = projectMode || lesson.order === 1;
    const inputField = course.id === 'javascript'
        ? `<div class="form-field program-input-field"><label for="program-input">Program input · one response per line</label><textarea id="program-input" class="program-input" data-stdin="${escapeHtml(draftKey)}" maxlength="16000" autocapitalize="off" autocomplete="off" autocorrect="off" spellcheck="false" placeholder="Optional input for input() or readline()">${escapeHtml(state.stdinDrafts[draftKey] ?? '')}</textarea></div>`
        : '';
    return `
        <section class="panel-card code-card" aria-label="Code practice">
            <div class="code-toolbar"><span>${escapeHtml(getLanguage(course.id).entry)} · local draft</span><span>Saved on this device</span></div>
            <div class="editor-wrap"><pre class="line-numbers" aria-hidden="true">1</pre><textarea class="code-input" data-draft="${escapeHtml(draftKey)}" aria-label="${escapeHtml(course.title)} code editor" autocapitalize="off" autocomplete="off" autocorrect="off" spellcheck="false" maxlength="20000">${escapeHtml(code)}</textarea></div>
            <div class="code-actions">${action}<button class="secondary-button" type="button" data-action="reset-code" data-draft="${escapeHtml(draftKey)}" data-language="${escapeHtml(course.id)}" data-course-example="${useCourseExampleOnReset}">Reset starter</button></div>
            ${inputField}
            ${runtime.enabled && (course.id === 'html' || course.id === 'css') ? '<iframe class="sandbox-preview" title="Restricted HTML/CSS preview" sandbox="" referrerpolicy="no-referrer"></iframe>' : ''}
            ${runtime.enabled && course.id !== 'html' && course.id !== 'css' ? '<pre class="sandbox-output" aria-live="polite">Run your code to see the output.</pre>' : ''}
            <p class="support-note">${escapeHtml(runtime.text)}</p>
        </section>`;
}

function renderLesson(course: Course, milestone: Milestone, lesson: Lesson): void {
    setCurrentNav('home');
    const lessonIndex = milestone.lessons.findIndex(item => item.id === lesson.id);
    const previous = milestone.lessons[lessonIndex - 1];
    const next = milestone.lessons[lessonIndex + 1];
    const done = state.completedLessons.includes(lesson.id);
    const retrievalKey = `retrieval:${lesson.id}`;
    const practiceKey = `practice:${lesson.id}`;
    const retrievalVisible = revealed.has(retrievalKey);
    const practiceVisible = revealed.has(practiceKey);
    setPage(`
        <div class="lesson-topline"><a class="breadcrumb" href="#/course/${escapeHtml(course.id)}">← ${escapeHtml(course.title)} · ${escapeHtml(milestone.title)}</a><span class="course-meta">LESSON ${String(lesson.order).padStart(2, '0')} · ${lesson.estimated_minutes} MIN</span></div>
        <header class="lesson-heading"><div class="eyebrow">Milestone ${milestone.order} · ${escapeHtml(lesson.practice.kind.replaceAll('_', ' '))}</div><h1>${escapeHtml(lesson.title)}</h1><p>${escapeHtml(lesson.objective)}</p></header>
        <div class="lesson-grid">
            <div class="stack">
                <section class="panel-card"><h2>Learn</h2><p class="instruction">${escapeHtml(lesson.instruction)}</p></section>
                <section class="panel-card"><h2>Read</h2>${readingCards(lesson.reading_assignments)}</section>
                <section class="panel-card"><h2>Recall</h2><div class="question-box"><p>${escapeHtml(lesson.retrieval.question)}</p>
                    ${retrievalVisible ? `<div class="answer-box">${escapeHtml(lesson.retrieval.expected_answer)}</div>` : ''}
                    <div class="question-controls"><button class="quiet-button" type="button" data-action="reveal" data-reveal="${escapeHtml(retrievalKey)}">${retrievalVisible ? 'Hide suggested answer' : 'Show suggested answer'}</button></div>
                </div></section>
                <section class="panel-card"><h2>Practice</h2><p>${escapeHtml(lesson.practice.prompt)}</p>
                    ${practiceVisible ? caseCards(lesson.practice.cases) : ''}
                    <div class="question-controls"><button class="quiet-button" type="button" data-action="reveal" data-reveal="${escapeHtml(practiceKey)}">${practiceVisible ? 'Hide practice cases' : `Reveal ${lesson.practice.cases.length} practice cases`}</button></div>
                    <p class="support-note">Practice evaluation: ${escapeHtml(lesson.practice.evaluation)}. This is a learning aid, not an automatic grade.</p>
                </section>
                ${codeEditor(course, lesson)}
                <section class="panel-card"><h2>Before you finish</h2><p>${escapeHtml(lesson.completion)}</p>
                    <div class="footer-actions"><button class="primary-button" type="button" data-action="complete-lesson" data-lesson="${escapeHtml(lesson.id)}">${done ? 'Completed ✓' : 'Mark lesson complete'}</button>
                        ${previous ? `<a class="quiet-button" href="#/lesson/${escapeHtml(course.id)}/${escapeHtml(previous.id)}">← Previous</a>` : ''}
                        ${next ? `<a class="quiet-button" href="#/lesson/${escapeHtml(course.id)}/${escapeHtml(next.id)}">Next lesson →</a>` : `<a class="quiet-button" href="#/checkpoint/${escapeHtml(course.id)}/${escapeHtml(milestone.id)}">Checkpoint →</a>`}
                    </div>
                </section>
            </div>
            <aside class="stack">
                <section class="panel-card"><h2>Lesson guide</h2><p>Read the explanation, answer the retrieval question before revealing its suggestion, then write code and inspect the example cases.</p>
                    <div class="takeaway"><strong>Learning objective</strong><p>${escapeHtml(lesson.objective)}</p></div>
                    <div class="takeaway"><strong>Time estimate</strong><p>${lesson.estimated_minutes} minutes</p></div>
                </section>
                <section class="panel-card"><h2>What the practice means</h2><p>The case data is provided for your own checks. Runtime support varies by language; a successful run is not proof that the answer satisfies every course requirement.</p></section>
                <a class="secondary-button" href="#/project/${escapeHtml(course.id)}/${escapeHtml(milestone.id)}">Explore the milestone project →</a>
            </aside>
        </div>`);
    refreshEditorLines();
}

function renderCheckpoint(course: Course, milestone: Milestone): void {
    setCurrentNav('home');
    const questions = milestone.checkpoint.map((question, index) => {
        const mark = state.checkpointMarks[question.id];
        const answerVisible = revealed.has(`answer:${question.id}`);
        return `<article class="checkpoint-question">
            <div class="question-kind">${escapeHtml(question.kind)} · ${question.points} points · question ${index + 1}</div>
            <h3>${escapeHtml(question.question)}</h3>
            ${answerVisible ? `<div class="answer-box">${escapeHtml(question.answer)}</div>` : ''}
            <div class="question-controls">
                <button class="quiet-button" type="button" data-action="reveal" data-reveal="answer:${escapeHtml(question.id)}">${answerVisible ? 'Hide answer' : 'Reveal answer'}</button>
                <button class="quiet-button" type="button" data-action="mark-checkpoint" data-mark="got-it" data-question="${escapeHtml(question.id)}" aria-pressed="${mark === 'got-it'}">${mark === 'got-it' ? 'Got it ✓' : 'I can explain this'}</button>
                <button class="quiet-button" type="button" data-action="mark-checkpoint" data-mark="revisit" data-question="${escapeHtml(question.id)}" aria-pressed="${mark === 'revisit'}">${mark === 'revisit' ? 'Revisit ✓' : 'Revisit later'}</button>
            </div>
        </article>`;
    }).join('');
    const confident = milestone.checkpoint.filter(question => state.checkpointMarks[question.id] === 'got-it').length;
    setPage(`
        <div class="lesson-topline"><a class="breadcrumb" href="#/course/${escapeHtml(course.id)}">← ${escapeHtml(course.title)} · ${escapeHtml(milestone.title)}</a><span class="course-meta">${confident}/${milestone.checkpoint.length} SELF-CHECKS</span></div>
        <header class="lesson-heading"><div class="eyebrow">Milestone ${milestone.order} · checkpoint</div><h1>Pause and check your understanding.</h1><p>Try each prompt from memory first. Reveal the suggested response when you are ready, then mark whether you can explain the idea.</p></header>
        <div class="stack"><section class="panel-card"><h2>${escapeHtml(milestone.title)}</h2><p>${escapeHtml(milestone.teaching_note)}</p></section><section class="panel-card"><div class="question-list">${questions}</div></section>
        <section class="panel-card"><h2>Try the idea in code</h2><p>Use the small sandbox to test an example while you work through the questions. It does not grade answers or change checkpoint completion.</p></section>
        ${codeEditor(course, { ...milestone.lessons[0], id: `checkpoint-${milestone.id}` })}
        <div class="footer-actions"><a class="quiet-button" href="#/course/${escapeHtml(course.id)}">Back to course</a><a class="primary-button" href="#/project/${escapeHtml(course.id)}/${escapeHtml(milestone.id)}">Continue to project →</a></div></div>`);
    refreshEditorLines();
}

function renderProject(course: Course, milestone: Milestone): void {
    setCurrentNav('home');
    const project = milestone.project;
    const done = state.completedProjects.includes(project.id);
    const checked = new Set(state.projectChecks[project.id] ?? []);
    const projectCaseItems = project.acceptance_cases.map((item, index) =>
        `<li><details><summary>Acceptance case ${index + 1}</summary><pre>Input\n${escapeHtml(formatCase(item.input))}\n\nExpected behavior\n${escapeHtml(formatCase(item.expected))}</pre></details></li>`,
    ).join('');
    const checks = [...project.deliverables, ...project.critical_constraints].map((item, index) => {
        const key = String(index);
        return `<li><label><input type="checkbox" data-project-check="${escapeHtml(project.id)}" data-check="${key}" ${checked.has(key) ? 'checked' : ''}><span>${escapeHtml(item)}</span></label></li>`;
    }).join('');
    setPage(`
        <div class="lesson-topline"><a class="breadcrumb" href="#/course/${escapeHtml(course.id)}">← ${escapeHtml(course.title)} · ${escapeHtml(milestone.title)}</a><span class="course-meta">PROJECT ${String(milestone.order).padStart(2, '0')}</span></div>
        <header class="lesson-heading"><div class="eyebrow">Milestone ${milestone.order} · project</div><h1>${escapeHtml(project.title)}</h1><p>${escapeHtml(project.brief)}</p></header>
        <div class="lesson-grid">
            <div class="stack">
                ${codeEditor(course, { ...milestone.lessons[0], id: project.id }, true)}
                <section class="panel-card"><h2>Project notes</h2><p>Write down your design, observed results and one thing you changed after testing.</p><div class="form-field"><label for="project-notes">Your notes</label><textarea id="project-notes" data-project-notes="${escapeHtml(project.id)}" maxlength="10000" placeholder="Plan, observations, setup steps, and explanation…">${escapeHtml(state.projectNotes[project.id] ?? '')}</textarea></div></section>
                <section class="panel-card"><h2>Deliverables and constraints</h2><ul class="constraint-list">${checks}</ul><div class="footer-actions"><button class="primary-button" type="button" data-action="complete-project" data-project="${escapeHtml(project.id)}">${done ? 'Project marked complete ✓' : 'Mark project complete'}</button><span class="course-meta">Self-reported · no automatic grading</span></div></section>
            </div>
            <aside class="stack">
                <section class="panel-card"><h2>Acceptance cases</h2><p>Use these example inputs and expected behaviors to guide your own tests. These checks do not run against your code on the public site.</p><ul class="practice-cases">${projectCaseItems}</ul></section>
                <section class="panel-card"><h2>Project rubric</h2><ul class="rubric-list">${project.rubric.map(row => `<li><span>${escapeHtml(row.criterion)}</span><span>${row.points} pts</span></li>`).join('')}</ul></section>
                <section class="panel-card"><h2>Evaluation boundary</h2><p>${escapeHtml(project.evaluation_status.replaceAll('_', ' '))}</p><ul class="constraint-list">${project.manual_review_requirements.map(item => `<li><label><span>${escapeHtml(item)}</span></label></li>`).join('')}</ul></section>
            </aside>
        </div>`);
    refreshEditorLines();
}

function renderProgress(): void {
    setCurrentNav('progress');
    const totalLessons = courses.reduce((total, course) => total + course.milestones.flatMap(unit => unit.lessons).length, 0);
    const totalMinutes = courses.reduce((total, course) => total + minutesFor(course), 0);
    const lessonsDone = state.completedLessons.filter(id => courses.some(course => course.milestones.some(unit => unit.lessons.some(lesson => lesson.id === id)))).length;
    const projectsDone = state.completedProjects.filter(id => courses.some(course => course.milestones.some(unit => unit.project.id === id))).length;
    const courseCards = courses.map(course => {
        const total = course.milestones.flatMap(unit => unit.lessons).length;
        const done = completedCount(course);
        return `<a class="course-card" href="#/course/${escapeHtml(course.id)}"><div class="course-card-top"><span class="tag">${done === total ? 'complete' : 'in progress'}</span><span class="course-meta">${done}/${total}</span></div><h3>${escapeHtml(course.title)}</h3><p>${formatMinutes(done ? course.milestones.flatMap(unit => unit.lessons).filter(lesson => state.completedLessons.includes(lesson.id)).reduce((sum, lesson) => sum + lesson.estimated_minutes, 0) : 0)} lesson time marked complete</p><div class="course-progress"><div class="progress-track"><span style="width:${courseProgress(course)}%"></span></div></div></a>`;
    }).join('');
    setPage(`
        <header class="course-header"><div class="eyebrow">Saved locally on this device</div><h1>Your progress</h1><p>Completion is self-reported. Estimates count lesson reading/practice time only, not project work or breaks.</p>
            <div class="course-stats"><span class="tag">${lessonsDone} / ${totalLessons} lessons</span><span class="tag">${projectsDone} projects marked complete</span><span class="tag">${formatMinutes(totalMinutes)} course time available</span></div>
        </header>
        <div class="section-title"><div><h2>Course by course</h2><p>Progress stays in this browser and is not synced between devices.</p></div></div>
        <section class="course-grid">${courseCards}</section>
        <div class="section-title"><div><h2>Storage and runtime notes</h2><p>Know what this site does and does not do.</p></div></div>
        <section class="course-grid"><article class="course-card"><span class="eyebrow">PRIVACY</span><h3>Local drafts</h3><p>Lesson code and progress are saved in this browser’s local storage. Code is not sent to a server by the in-browser runtimes.</p></article><article class="course-card"><span class="eyebrow">RUNTIMES</span><h3>Browser only</h3><p>JavaScript uses an isolated browser worker, Python uses a limited interpreter, and HTML/CSS use a restricted preview. TypeScript and other toolchains require your own environment.</p></article></section>`);
}

function render(): void {
    renderCourseNav();
    const route = parseRoute();
    if (route.page === 'home') renderHome();
    else if (route.page === 'progress') renderProgress();
    else if (route.page === 'course') renderCourse(route.course);
    else if (route.page === 'lesson') renderLesson(route.course, route.milestone, route.lesson);
    else if (route.page === 'checkpoint') renderCheckpoint(route.course, route.milestone);
    else renderProject(route.course, route.milestone);
    const sidebar = document.querySelector<HTMLElement>('#course-sidebar');
    const menu = document.querySelector<HTMLButtonElement>('.mobile-menu');
    sidebar?.classList.remove('open');
    menu?.setAttribute('aria-expanded', 'false');
}

function refreshEditorLines(): void {
    document.querySelectorAll<HTMLTextAreaElement>('.code-input').forEach(editor => {
        const numbers = editor.closest('.editor-wrap')?.querySelector<HTMLElement>('.line-numbers');
        if (!numbers) return;
        numbers.textContent = Array.from({ length: editor.value.split('\n').length }, (_, index) => String(index + 1)).join('\n');
        if (!syncedEditors.has(editor)) {
            editor.addEventListener('scroll', () => { numbers.scrollTop = editor.scrollTop; }, { passive: true });
            syncedEditors.add(editor);
        }
    });
}

function handleCodeInput(editor: HTMLTextAreaElement): void {
    state.codeDrafts[editor.dataset.draft ?? ''] = editor.value;
    scheduleSaveState();
    refreshEditorLines();
}

function setOutput(element: HTMLElement, text: string, error = false): void {
    element.textContent = text;
    element.dataset.error = error ? 'true' : 'false';
}

async function runCode(button: HTMLButtonElement): Promise<void> {
    const draft = button.dataset.draft ?? '';
    const editor = document.querySelector<HTMLTextAreaElement>(`.code-input[data-draft="${CSS.escape(draft)}"]`);
    if (!editor) throw new Error('The code editor is no longer available.');
    const language = button.dataset.language ?? '';
    const source = editor.value;
    const output = document.querySelector<HTMLElement>('.sandbox-output');
    const originalText = button.textContent ?? 'Run';
    let controller: AbortController | undefined;
    runController?.abort();
    runController = undefined;
    button.disabled = true;
    button.textContent = 'Running…';
    try {
        if (language === 'python') {
            if (output) setOutput(output, runPythonMini(source) || 'Program finished without printed output.');
            return;
        }
        if (language === 'html' || language === 'css') {
            const frame = document.querySelector<HTMLIFrameElement>('.sandbox-preview');
            if (!frame) throw new Error('The preview frame is not available.');
            const html = language === 'html' ? source : getLanguage('html').source;
            const css = language === 'css' ? source : '';
            frame.srcdoc = previewDocument(html, css);
            showNotice('Preview updated. Scripts and external resources are disabled.');
            return;
        }
        controller = new AbortController();
        runController = controller;
        const stdin = document.querySelector<HTMLTextAreaElement>(`.program-input[data-stdin="${CSS.escape(draft)}"]`)?.value ?? '';
        const result = await runBrowserScript(source, stdin, controller.signal);
        const phase = result.phases[0];
        const text = [phase?.stdout.trimEnd(), phase?.stderr.trimEnd(), result.message].filter(Boolean).join('\n');
        if (output) setOutput(output, text || 'Program finished without printed output.', result.status !== 'success');
    } catch (error) {
        if (output) setOutput(output, error instanceof Error ? error.message : String(error), true);
    } finally {
        button.disabled = false;
        button.textContent = originalText;
        if (runController === controller) runController = undefined;
    }
}

function handleClick(event: MouseEvent): void {
    const target = event.target;
    if (!(target instanceof Element)) return;
    const control = target.closest<HTMLElement>('[data-action]');
    if (!control) return;
    const action = control.dataset.action;
    if (action === 'toggle-menu') {
        const sidebar = document.querySelector<HTMLElement>('#course-sidebar');
        const menu = control as HTMLButtonElement;
        const open = sidebar?.classList.toggle('open') ?? false;
        menu.setAttribute('aria-expanded', String(open));
    } else if (action === 'reveal') {
        const key = control.dataset.reveal;
        if (key) {
            if (revealed.has(key)) revealed.delete(key);
            else revealed.add(key);
            render();
        }
    } else if (action === 'complete-lesson') {
        const id = control.dataset.lesson;
        if (id && !state.completedLessons.includes(id)) state.completedLessons.push(id);
        saveStateNow();
        showNotice('Lesson marked complete on this device.');
        render();
    } else if (action === 'mark-checkpoint') {
        const id = control.dataset.question;
        const mark = control.dataset.mark;
        if (id && (mark === 'got-it' || mark === 'revisit')) {
            state.checkpointMarks[id] = mark;
            saveStateNow();
            render();
        }
    } else if (action === 'complete-project') {
        const id = control.dataset.project;
        if (id && !state.completedProjects.includes(id)) state.completedProjects.push(id);
        saveStateNow();
        showNotice('Project marked complete. This is a self-check, not an automated grade.');
        render();
    } else if (action === 'reset-code') {
        const draft = control.dataset.draft ?? '';
        const language = control.dataset.language ?? '';
        const editor = document.querySelector<HTMLTextAreaElement>(`.code-input[data-draft="${CSS.escape(draft)}"]`);
        if (!editor) return;
        const course = findCourse(language);
        const starter = control.dataset.courseExample === 'true' && course?.first_example
            ? course.first_example
            : createWorkspace(language).files[0].content;
        editor.value = starter;
        handleCodeInput(editor);
        showNotice('Code reset to the course starter.');
    } else if (action === 'run-code') {
        void runCode(control as HTMLButtonElement).catch(error => showNotice(error instanceof Error ? error.message : String(error)));
    }
}

function handleChange(event: Event): void {
    const target = event.target;
    if (target instanceof HTMLInputElement && target.matches('[data-project-check]')) {
        const id = target.dataset.projectCheck ?? '';
        const check = target.dataset.check ?? '';
        const checks = new Set(state.projectChecks[id] ?? []);
        if (target.checked) checks.add(check);
        else checks.delete(check);
        state.projectChecks[id] = [...checks];
        saveStateNow();
    }
}

document.addEventListener('click', handleClick);
document.addEventListener('input', event => {
    const target = event.target;
    if (target instanceof HTMLTextAreaElement && target.matches('.code-input')) handleCodeInput(target);
    if (target instanceof HTMLTextAreaElement && target.matches('.program-input')) {
        state.stdinDrafts[target.dataset.stdin ?? ''] = target.value;
        scheduleSaveState();
    }
    if (target instanceof HTMLTextAreaElement && target.matches('[data-project-notes]')) {
        state.projectNotes[target.dataset.projectNotes ?? ''] = target.value;
        scheduleSaveState();
    }
});
document.addEventListener('change', handleChange);
document.addEventListener('keydown', event => {
    if (event.key === 'Escape') {
        const sidebar = document.querySelector<HTMLElement>('#course-sidebar');
        const menu = document.querySelector<HTMLButtonElement>('.mobile-menu');
        sidebar?.classList.remove('open');
        menu?.setAttribute('aria-expanded', 'false');
    }
    if (event.key === '/' && !(event.target instanceof HTMLInputElement) && !(event.target instanceof HTMLTextAreaElement)) {
        event.preventDefault();
        courseSearch.focus();
    }
    if (event.key === 'Tab' && event.target instanceof HTMLTextAreaElement && event.target.matches('.code-input')) {
        event.preventDefault();
        const input = event.target;
        const start = input.selectionStart;
        const end = input.selectionEnd;
        if (!event.shiftKey) {
            input.setRangeText('    ', start, end, 'end');
        } else {
            const lineStart = input.value.lastIndexOf('\n', Math.max(0, start - 1)) + 1;
            const leading = input.value.slice(lineStart, start);
            const remove = leading.match(/^ {1,4}/)?.[0].length ?? 0;
            if (remove) input.setRangeText('', lineStart, lineStart + remove, 'preserve');
        }
        handleCodeInput(input);
    }
});
courseSearch.addEventListener('input', () => {
    renderCourseNav();
    if (parseRoute().page === 'home') renderHome();
});
window.addEventListener('hashchange', () => {
    saveStateNow();
    render();
    content.focus({ preventScroll: true });
    window.scrollTo(0, 0);
});
window.addEventListener('pagehide', saveStateNow);

loadState();
render();

'use strict';

// All labels and descriptions are authored in the local HTML. No external
// data, dynamic HTML insertion, network activity, or browser persistence.
const diagramGroups = [...document.querySelectorAll('[data-walkthrough]')];

for (const diagram of diagramGroups) {
    const stages = [...diagram.querySelectorAll('[data-walkthrough-step]')];
    const insight = diagram.querySelector('.diagram-insight');
    if (!stages.length || !insight) continue;

    function selectStage(stage) {
        if (!stages.includes(stage)) return;
        const selected = stages.indexOf(stage);
        diagram.dataset.interacted = 'true';
        diagram.classList.remove('show-click-hint');
        for (const other of stages) {
            other.setAttribute('aria-pressed', String(other === stage));
        }
        diagram.dataset.activeStep = String(selected);
        insight.textContent = stage.dataset.detail;
    }

    stages.forEach((stage) => {
        stage.disabled = false;
        stage.addEventListener('click', () => selectStage(stage));
        // Arrow keys are an optional shortcut; Tab and Enter still work natively.
        stage.addEventListener('keydown', (event) => {
            let offset = 0;
            if (event.key === 'ArrowRight' || event.key === 'ArrowDown') offset = 1;
            else if (event.key === 'ArrowLeft' || event.key === 'ArrowUp') offset = -1;
            else return;
            event.preventDefault();
            const next = stages[(stages.indexOf(stage) + offset + stages.length) % stages.length];
            selectStage(next);
            next.focus();
        });
    });
}

if (diagramGroups.length) {
    document.querySelectorAll('.walkthrough-hint').forEach((hint) => {
        hint.hidden = false;
    });
}


// Offer three brief pulses once stages enter view.
if ('IntersectionObserver' in window) {
    const hintObserver = new IntersectionObserver((entries, observer) => {
        for (const entry of entries) {
            if (!entry.isIntersecting) continue;
            const diagram = entry.target.closest('[data-walkthrough]');
            if (diagram) {
                diagram.classList.toggle('show-click-hint',
                    entry.isIntersecting && diagram.dataset.interacted !== 'true');
            }
            observer.unobserve(entry.target);
        }
    }, { threshold: 0.25 });
    for (const diagram of diagramGroups) {
        const graph = diagram.querySelector('.diagram-graph');
        if (graph) hintObserver.observe(graph);
    }
} else {
    diagramGroups.forEach(diagram => diagram.classList.add('show-click-hint'));
}

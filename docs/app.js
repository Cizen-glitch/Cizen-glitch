'use strict';
(function () {
  var form = document.getElementById('command');
  var field = document.getElementById('cmd');
  var output = document.getElementById('output');
  var clear = document.getElementById('clear');
  if (!form || !field || !output || !clear) return;
  var answers = {
    help: 'Available commands: help, about, projects, stack, principles, links, contact, clear',
    about: 'CIZEN builds practical digital products across web, education, productivity and automation.',
    projects: '01 ProgressXP — productivity and learning — progress-xp.elitedigitaleducation.in\n02 DLC Learning Platform — web.dlcthelearningclub.in\n03 Elite Website Studio — getwebsite.elitedigitaleducation.in\n04 Property Suraksha — propertysuraksha.com',
    stack: 'HTML · CSS · JavaScript · PHP · WordPress · Git · GitHub · APIs · Webhooks · Analytics',
    principles: 'Ship thoughtfully. Automate carefully. Keep learning. Make it useful.',
    links: 'GitHub: https://github.com/Cizen-glitch\nStudio: https://getwebsite.elitedigitaleducation.in/',
    contact: 'For development discussions, reach out through GitHub: https://github.com/Cizen-glitch'
  };
  function add(text, cls) {
    var p = document.createElement('p');
    p.textContent = text;
    if (cls) p.className = cls;
    output.appendChild(p);
    output.scrollTop = output.scrollHeight;
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var query = field.value.trim().toLowerCase();
    if (!query) return;
    add('guest@cizen ~ $ ' + query);
    if (query === 'clear') output.replaceChildren();
    else if (Object.prototype.hasOwnProperty.call(answers, query)) add(answers[query], 'answer');
    else add('Unknown command. Type "help" for available commands.', 'error');
    field.value = '';
  });
  clear.addEventListener('click', function () { output.replaceChildren(); field.focus(); });
})();

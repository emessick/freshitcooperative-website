// Small enhancements only. Every page reads fine with scripts off.
(function () {
  // Footer year
  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  // Mobile menu
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Contact form: opens the visitor's mail app with a tidy, pre-filled message.
  // There is no server behind these sites, so nothing is stored or sent from the page itself.
  var form = document.querySelector('form[data-mailto]');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var to = form.getAttribute('data-mailto');
      var get = function (id) {
        var el = form.querySelector('#' + id);
        return el ? el.value.trim() : '';
      };
      var topic = get('f-topic') || 'General inquiry';
      var lines = [
        'Name: ' + get('f-name'),
        'Company: ' + get('f-company'),
        'Email: ' + get('f-email'),
        'Phone: ' + get('f-phone'),
        'Locations: ' + get('f-locations'),
        'Topic: ' + topic,
        '',
        get('f-message')
      ];
      var href = 'mailto:' + to +
        '?subject=' + encodeURIComponent(topic + ' (' + (get('f-company') || get('f-name')) + ')') +
        '&body=' + encodeURIComponent(lines.join('\n'));
      window.location.href = href;
      var note = document.getElementById('form-status');
      if (note) {
        note.textContent = 'Your mail app should open with the message ready to send. If it does not, email us at ' + to + '.';
      }
    });
  }
})();

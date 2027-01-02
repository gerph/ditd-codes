// The site works without this. It makes the front page's example into a way to
// choose a code, and adds buttons that copy the text for a README.
(function () {
  'use strict';

  document.documentElement.classList.add('script');

  const form = document.querySelector('.chooser');
  if (form) {
    const link = document.querySelector('.result a');
    const strip = document.querySelectorAll('.narrow .cell');
    const show = function () {
      let code = '';
      form.querySelectorAll('fieldset').forEach(function (stage, position) {
        const letter = stage.querySelector('input:checked').value;
        stage.querySelector('.cell').textContent = letter;
        strip[position].textContent = letter;
        code += letter;
      });
      link.href = form.dataset.pages.replace('HJAA', code);
      link.textContent = 'See what ' + code + ' means, and how to use it';
    };
    form.addEventListener('change', show);
    // A browser may restore the choices made before the page was reloaded.
    window.addEventListener('pageshow', show);
    show();
  }

  if (navigator.clipboard) {
    document.querySelectorAll('pre.copy').forEach(function (block) {
      const button = document.createElement('button');
      button.className = 'copy';
      button.type = 'button';
      button.textContent = 'Copy';
      button.addEventListener('click', function () {
        navigator.clipboard.writeText(block.textContent).then(function () {
          button.textContent = 'Copied';
        }, function () {
          button.textContent = 'Could not copy';
        });
        setTimeout(function () { button.textContent = 'Copy'; }, 2000);
      });
      block.after(button);
    });
  }
}());

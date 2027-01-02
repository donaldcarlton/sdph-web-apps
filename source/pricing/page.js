/* SDPH pricing page: phone action bar and scroll reveal.
   Content stays visible if this script does not run. */
(function () {
  var all = document.querySelectorAll('.sdph-pc-page');
  var root = all[all.length - 1];
  if (!root) return;

  /* Phones: an action bar that appears once the top of the page is out of view.
     Its text and button follow the section on screen (individuals, teams, events),
     and it steps aside at the closing band, which has the same buttons. */
  var marked = root.querySelectorAll('[data-pc-bar]');
  if (marked.length && 'IntersectionObserver' in window && !document.querySelector('.sdph-pc-sticky')) {
    var bar = document.createElement('div');
    bar.className = 'sdph-pc-sticky';
    bar.setAttribute('role', 'region');
    bar.setAttribute('aria-label', 'Book or request a quote');
    var text = document.createElement('span');
    var link = document.createElement('a');
    bar.appendChild(text); bar.appendChild(link);
    var fallback = root.getAttribute('data-pc-bar-default') || '';
    var current = '';
    function show(value) {
      if (!value || value === current) return;
      var parts = value.split('|');
      if (parts.length < 3) return;
      current = value;
      text.textContent = parts[0]; link.textContent = parts[1]; link.setAttribute('href', parts[2]);
    }
    show(fallback || marked[0].getAttribute('data-pc-bar'));
    document.body.appendChild(bar);
    /* Observers only: nothing runs while the page is scrolling */
    var firstSec = marked[0];
    var closeSec = root.querySelector('.sdph-pc-close');
    var past = false, atClose = false, inView = [];
    var place = function () { bar.classList.toggle('sdph-pc-sticky-on', past && !atClose); };
    /* "past" is true once the first priced section has reached the upper part of the screen, or is above it.
       The tall top margin keeps this right after a jump, such as a tap on a link back to the top. */
    new IntersectionObserver(function (es) { var e = es[es.length - 1]; past = e.isIntersecting; place(); }, { rootMargin: '100000px 0px -60% 0px' }).observe(firstSec);
    if (closeSec) new IntersectionObserver(function (es) { var e = es[es.length - 1]; atClose = e.isIntersecting; place(); }).observe(closeSec);
    /* the section crossing the middle of the screen decides what the bar says */
    var which = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var i = inView.indexOf(e.target);
        if (e.isIntersecting && i < 0) inView.push(e.target);
        if (!e.isIntersecting && i >= 0) inView.splice(i, 1);
      });
      show(inView.length ? inView[inView.length - 1].getAttribute('data-pc-bar') : fallback);
    }, { rootMargin: '-50% 0px -50% 0px' });
    [].forEach.call(marked, function (el) { which.observe(el); });
  }

  if (!('IntersectionObserver' in window)) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  root.classList.add('sdph-pc-anim');

  var reveal = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (!entry.isIntersecting) return;
      var el = entry.target;
      reveal.unobserve(el);
      var group = [].filter.call(el.parentNode.children, function (c) { return c.classList.contains('sdph-pc-rv'); });
      var delay = Math.min(group.indexOf(el), 7) * 80;
      el.style.transitionDelay = delay + 'ms';
      el.classList.add('sdph-pc-in');
      setTimeout(function () { el.classList.remove('sdph-pc-rv', 'sdph-pc-in'); el.style.transitionDelay = ''; }, delay + 900);
    });
  }, { rootMargin: '0px 0px -6% 0px', threshold: 0.05 });
  [].forEach.call(root.querySelectorAll('.sdph-pc-rv'), function (el) { reveal.observe(el); });
})();

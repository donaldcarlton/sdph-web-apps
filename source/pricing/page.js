/* SDPH pricing page: review carousel, phone action bar, scroll reveal, and number count-up.
   Content stays visible if this script does not run. */
(function () {
  var all = document.querySelectorAll('.sdph-pc-page');
  var root = all[all.length - 1];
  if (!root) return;

  /* Review carousel: arrows, swipe, slide counter, and "Read more" on long reviews */
  [].forEach.call(root.querySelectorAll('[data-pc-carousel]'), function (box) {
    var view = box.querySelector('.sdph-pc-rc-view');
    var track = box.querySelector('.sdph-pc-rc-track');
    var cards = track.children;
    var prev = box.querySelector('[data-pc-prev]');
    var next = box.querySelector('[data-pc-next]');
    var label = box.querySelector('[data-pc-count-label]');
    var index = 0;
    box.classList.add('sdph-pc-rc-on');
    function gap() { return parseFloat(getComputedStyle(track).columnGap) || 0; }
    function step() { return cards[0].getBoundingClientRect().width + gap(); }
    function last() { return Math.max(0, cards.length - Math.max(1, Math.round((view.clientWidth + gap()) / step()))); }
    function update() {
      index = Math.max(0, Math.min(index, last()));
      track.style.transform = 'translateX(' + (-index * step()) + 'px)';
      label.textContent = (index + 1) + ' / ' + (last() + 1);
      prev.disabled = index === 0;
      next.disabled = index === last();
    }
    prev.addEventListener('click', function () { index--; update(); });
    next.addEventListener('click', function () { index++; update(); });
    view.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') { index--; update(); }
      if (e.key === 'ArrowRight') { index++; update(); }
    });
    var startX = null;
    view.addEventListener('touchstart', function (e) { startX = e.touches[0].clientX; }, { passive: true });
    view.addEventListener('touchend', function (e) {
      if (startX === null) return;
      var dx = e.changedTouches[0].clientX - startX;
      startX = null;
      if (Math.abs(dx) > 40) { index += dx < 0 ? 1 : -1; update(); }
    });
    window.addEventListener('resize', update);
    [].forEach.call(box.querySelectorAll('.sdph-pc-rc-quote'), function (quote) {
      if (quote.scrollHeight <= quote.clientHeight + 4) return;
      var more = document.createElement('button');
      more.type = 'button';
      more.className = 'sdph-pc-rc-more';
      more.textContent = 'Read more';
      more.setAttribute('aria-expanded', 'false');
      more.addEventListener('click', function () {
        var open = quote.classList.toggle('sdph-pc-rc-open');
        more.textContent = open ? 'Show less' : 'Read more';
        more.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
      quote.parentNode.insertBefore(more, quote.nextSibling);
    });
    update();
  });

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
    var firstSec = root.querySelector('.sdph-pc-logos') || root.firstElementChild;
    var closeSec = root.querySelector('.sdph-pc-close');
    var past = false, atClose = false, inView = [];
    var place = function () { bar.classList.toggle('sdph-pc-sticky-on', past && !atClose); };
    /* "past" is true once the first section under the hero has reached the upper part of the screen, or is above it.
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

  function format(n, dec) { return n.toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec }); }
  var count = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (!entry.isIntersecting) return;
      var el = entry.target;
      count.unobserve(el);
      var end = parseFloat(el.getAttribute('data-pc-count'));
      var dec = parseInt(el.getAttribute('data-pc-dec') || '0', 10);
      var suffix = el.getAttribute('data-pc-suffix') || '';
      if (document.hidden) return; /* tab in the background: leave the final number in place */
      var order = [].indexOf.call(root.querySelectorAll('[data-pc-count]'), el);
      var start = null, duration = 1100 + 280 * Math.max(order, 0), done = false; /* numbers land one after another, left to right */
      function finish() { done = true; el.textContent = format(end, dec) + suffix; }
      function step(t) {
        if (done) return;
        if (start === null) start = t;
        var p = Math.min((t - start) / duration, 1);
        if (p >= 1) { finish(); return; }
        el.textContent = format(end * (1 - Math.pow(1 - p, 3)), dec) + suffix;
        requestAnimationFrame(step);
      }
      el.textContent = format(0, dec) + suffix;
      requestAnimationFrame(step);
      setTimeout(finish, duration + 400); /* failsafe: the number always lands, even if animation frames stall */
    });
  }, { threshold: 0.6 });
  [].forEach.call(root.querySelectorAll('[data-pc-count]'), function (el) { count.observe(el); });
})();

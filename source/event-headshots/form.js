<script>
/* SDPH quote form: follow-up questions, validation, tracking, and delivery to the lead webhook. */
(function () {
  var HOOK = '__HOOK__';
  var EVENTS = { event: 'quote_requested_events', team: 'quote_requested_teams' };
  var TRAP = 'qf_leave_blank';
  function each(list, fn) { [].forEach.call(list, fn); }
  function esc(t) { return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function iso(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function day(v) { var p = String(v).split('-'), d = new Date(+p[0], +p[1] - 1, +p[2]); return isNaN(d) ? null : d; }
  function nice(v, short) {
    var d = v ? day(v) : null;
    if (!d) return v || '';
    return d.toLocaleDateString('en-US', short ? { weekday: 'short', month: 'short', day: 'numeric' } : { weekday: 'short', month: 'short', day: 'numeric', year: 'numeric' });
  }
  var GA4 = 'G-SL7J54Q94Z';
  /* Each event goes to the data layer twice: once as a plain object (for Tag Manager triggers)
     and once as a Google tag command, which is what records it in Google Analytics. */
  function track(data) {
    try {
      var dl = (window.dataLayer = window.dataLayer || []);
      var name = data.event, p = { send_to: GA4 }, k;
      for (k in data) if (k !== 'event') p[k] = data[k];
      dl.push(data);
      (function () { dl.push(arguments); })('event', name, p);
    } catch (x) {}
  }

  each(document.querySelectorAll('form.sdph-qf'), function (form) {
    if (form.getAttribute('data-qf-ready')) return;
    form.setAttribute('data-qf-ready', '1');
    var kind = form.getAttribute('data-qf') || 'quote';
    var done = form.nextElementSibling;
    var errBox = form.querySelector('.sdph-qf-err');
    var btn = form.querySelector('.sdph-qf-btn');
    var started = Date.now(), touched = false;
    var today = iso(new Date());
    each(form.querySelectorAll('input[type=date]'), function (i) { i.min = today; });

    function label(el) {
      if (el.getAttribute('data-qf-label')) return el.getAttribute('data-qf-label');
      var box = el.closest ? el.closest('.sdph-qf-f') : null;
      var t = box ? box.querySelector('legend, span') : null;
      var text = t ? t.cloneNode(true) : null;
      if (text) each(text.querySelectorAll('i, em, .sdph-qf-msg'), function (n) { n.parentNode.removeChild(n); });
      return text ? text.textContent.replace(/\s+/g, ' ').trim() : el.name;
    }
    function value(name) { var el = form.elements[name]; return el && el.value ? String(el.value).trim() : ''; }
    /* A field that is hidden or switched off counts as empty, so follow-up questions can be nested. */
    function live(name) {
      var el = form.elements[name];
      if (!el) return '';
      var one = el.length && !el.tagName ? el[0] : el;
      if (one.disabled) return '';
      if (one.type === 'checkbox') return one.checked ? String(one.value) : '';
      return String(el.value || '').trim();
    }
    /* Rules: "field=Value|Other value" matches listed answers. "field>=250" matches when the largest number typed is at least 250. */
    function matches(rule) {
      var m = String(rule).match(/^([\w-]+)(>=|=)(.*)$/);
      if (!m) return false;
      var v = live(m[1]);
      if (m[2] === '>=') {
        var nums = (v.replace(/,/g, '').match(/\d+(\.\d+)?/g) || []).map(Number);
        return nums.length > 0 && Math.max.apply(null, nums) >= +m[3];
      }
      return m[3].split('|').indexOf(v) > -1;
    }
    function sync() {
      for (var pass = 0; pass < 4; pass++) {
        var changed = false;
        each(form.querySelectorAll('[data-qf-show]'), function (box) {
          var show = matches(box.getAttribute('data-qf-show'));
          if (box.hidden === show) changed = true;
          box.hidden = !show;
          each(box.querySelectorAll('input, select, textarea'), function (c) { c.disabled = !show; });
        });
        if (!changed) break;
      }
      /* A tick box can switch a field off, as "Date not set yet" does for the date. */
      each(form.querySelectorAll('[data-qf-off]'), function (tick) {
        var target = form.elements[tick.getAttribute('data-qf-off')];
        if (!target) return;
        if (tick.checked && !target.disabled) { target.value = ''; clear(target); }
        target.disabled = tick.checked;
      });
      /* A label can change with an answer, as "Event date" becomes "First day of the event". */
      each(form.querySelectorAll('[data-qf-alt]'), function (el) {
        if (!el.getAttribute('data-qf-base')) el.setAttribute('data-qf-base', el.textContent);
        el.textContent = matches(el.getAttribute('data-qf-alt')) ? el.getAttribute('data-qf-alt-text') : el.getAttribute('data-qf-base');
      });
      plan();
      /* Marks empty date boxes so iPhones can show a hint in them (see form.css). */
      each(form.querySelectorAll('input[type=date]'), function (d) { d.classList.toggle('sdph-qf-blank', !d.value); });
    }
    /* Dates drive the coverage questions.
       One date: a single required "Coverage needed" picker.
       A last day after the first: one picker per event date (two to seven days), each able to say "No coverage this day".
       Date not set yet: "Coverage needed" also offers "Multiple days", which asks how many days and shows that many undated pickers. */
    var MAXDAYS = 7, SKIP = 'No coverage this day', MULTI = 'Multiple days', LONG = 'More than 7 days', dated = false, wasDated = false, spanDays = 0;
    function show(box, on) {
      if (!box) return;
      box.hidden = !on;
      each(box.querySelectorAll('input, select, textarea'), function (c) { c.disabled = !on; });
    }
    function option(pick, flag, text, on) {
      var opt = pick.querySelector('option[' + flag + ']');
      if (on && !opt) {
        opt = document.createElement('option');
        opt.textContent = text;
        opt.setAttribute(flag, '');
        pick.insertBefore(opt, pick.options[pick.options.length - 1]);
      }
      if (!on && opt) { if (pick.value === text) pick.value = ''; pick.removeChild(opt); }
    }
    function plan() {
      var part = function (n) { return form.querySelector('[data-qf-plan="' + n + '"]'); };
      var start = form.elements.event_date, end = form.elements.end_date, cover = form.elements.coverage;
      if (!part('end') || !start || !end || !cover) return;
      var tbd = start.disabled;
      show(part('end'), !tbd);
      var a = day(live('event_date')), b = day(live('end_date'));
      end.min = a ? iso(a) : today;
      spanDays = a ? (b && b > a ? Math.round((b - a) / 864e5) + 1 : 1) : 0;
      dated = spanDays >= 2 && spanDays <= MAXDAYS;
      var long = spanDays > MAXDAYS;
      /* A half or full day already chosen carries over to day 1 when a last day is added. */
      var carry = dated && !wasDated && cover.value && cover.value !== MULTI && form.elements.day_1 && !form.elements.day_1.value ? cover.value : '';
      wasDated = dated;
      show(part('cover'), !dated && !long);
      option(cover, 'data-qf-multi', MULTI, tbd);
      var counting = tbd && live('coverage') === MULTI;
      show(part('count'), counting);
      var count = counting ? live('days') : '';
      var n = dated ? spanDays : (parseInt(count, 10) || 0);
      if (n > MAXDAYS) n = 0;
      show(part('note'), long || count === LONG);
      var first = form.querySelector('[data-qf-first]');
      if (first) first.textContent = spanDays >= 2 ? 'First day of the event' : 'Event date';
      for (var i = 1; ; i++) {
        var pick = form.elements['day_' + i];
        if (!pick) break;
        show(pick.parentNode, i <= n);
        if (i > n) continue;
        pick.parentNode.querySelector('span').textContent = 'Day ' + i + ' coverage' +
          (dated ? ' (' + nice(iso(new Date(a.getFullYear(), a.getMonth(), a.getDate() + i - 1)), true) + ')' : '');
        option(pick, 'data-qf-skip', SKIP, dated);
        if (i === 1 && carry) pick.value = carry;
      }
    }
    function clear(el) {
      el.removeAttribute('aria-invalid');
      var m = el.parentNode.querySelector('.sdph-qf-msg');
      if (m) m.parentNode.removeChild(m);
    }
    function flag(el, text) {
      clear(el);
      el.setAttribute('aria-invalid', 'true');
      var m = document.createElement('span');
      m.className = 'sdph-qf-msg';
      m.textContent = text;
      el.parentNode.appendChild(m);
    }
    function check() {
      var first = null, names = [];
      each(form.querySelectorAll('input, select, textarea'), function (el) {
        if (el.disabled || el.type === 'checkbox' || el.name === TRAP) return;
        clear(el);
        var v = String(el.value || '').trim(), bad = '';
        if (el.required && !v) bad = el.getAttribute('data-qf-msg') || 'Please fill this in.';
        else if (el.type === 'email' && v && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) bad = 'That email address looks incomplete. Please check it.';
        else if (el.type === 'date' && v && v < today) bad = 'Choose a date that has not passed.';
        else if (el.name === 'end_date' && v && value('event_date') && v < value('event_date')) bad = 'The last day cannot be before the event date.';
        if (bad) { flag(el, bad); names.push(el.name); if (!first) first = el; }
      });
      if (first) track({ event: 'quote_form_error', quote_form: kind, quote_form_fields: names.join(',') });
      return first;
    }
    function fail() {
      errBox.innerHTML = 'Sorry, that did not go through. Please try again, call <a href="tel:+16196188003">(619) 618-8003</a>, or email <a href="mailto:info@sandiegoprofessionalheadshots.com">info@sandiegoprofessionalheadshots.com</a>.';
      errBox.hidden = false;
      btn.disabled = false;
      btn.textContent = 'Request My Quote';
    }
    function finish(name, email, spam) {
      var first = name.split(/\s+/)[0];
      var f = done.querySelector('[data-qf-first]'), e = done.querySelector('[data-qf-email]');
      if (f && first) f.textContent = ', ' + first;
      if (e && email) e.textContent = email;
      form.hidden = true;
      done.hidden = false;
      try { done.focus({ preventScroll: true }); done.scrollIntoView({ block: 'center' }); } catch (x) {}
      if (!spam) track({ event: EVENTS[kind] || 'quote_requested', quote_form: kind });
    }
    function begin() {
      if (touched) return;
      touched = true;
      track({ event: 'quote_form_started', quote_form: kind });
    }
    form.addEventListener('change', function () { begin(); sync(); });
    form.addEventListener('input', function (e) {
      begin();
      if (e.target.getAttribute && e.target.getAttribute('aria-invalid')) clear(e.target);
      sync();
    });
    sync();

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      errBox.hidden = true;
      var bad = check();
      if (bad) { try { bad.focus(); } catch (x) {} return; }
      var name = value('name'), email = value('email');
      /* Spam checks: a hidden field real visitors never fill, and a form sent faster than a person can type.
         A flagged request is still delivered, marked as possible spam, so a real lead is never lost unseen. */
      var spam = value(TRAP) ? 'hidden field was filled' : (Date.now() - started < 2500 ? 'sent within seconds of loading' : '');
      if (!/^https:\/\//.test(HOOK)) { fail(); return; }
      /* Every form type sends the same core keys (name, email, date, location, headcount, summary, subject, status),
         so one webhook and one lead log serve the event, team and general quote forms alike. */
      var data = new URLSearchParams(), groups = {}, rows = [], seen = {}, section = '';
      each(form.querySelectorAll('input, select, textarea'), function (el) {
        if (el.disabled || !el.name || el.name === TRAP) return;
        var box = el.closest ? el.closest('.sdph-qf-f') : null;
        if (box && box.getAttribute('data-qf-group')) section = box.getAttribute('data-qf-group');
        var v = String(el.value || '').trim();
        var as = el.getAttribute('data-qf-as');
        if (el.type === 'checkbox' || el.type === 'radio') {
          if (!groups[el.name]) { groups[el.name] = { name: el.name, label: label(el), picks: [], section: section }; rows.push(groups[el.name]); }
          if (el.checked) {
            groups[el.name].picks.push(v);
            if (as && !seen[as]) { seen[as] = 1; data.append(as, v); }
          }
          return;
        }
        var shown = el.type === 'date' ? nice(v) : v;
        data.append(el.name, v);
        if (as && v && !seen[as]) { seen[as] = 1; data.append(as, shown); }
        rows.push({ label: label(el), text: shown, section: section, kind: el.type });
        /* With a picker per date, the number of coverage days is counted from the pickers. */
        if (el.name === 'end_date' && dated) {
          var covered = 0;
          for (var d = 1; d <= spanDays; d++) if (form.elements['day_' + d] && form.elements['day_' + d].value !== SKIP) covered++;
          data.append('days', covered + (covered === 1 ? ' day' : ' days'));
          rows.push({ label: 'Days of headshot coverage', text: covered + ' of ' + spanDays + ' event days', section: section, kind: 'text' });
        }
      });
      /* The lead email leads with the contact details, whatever order the form asks in. */
      rows = rows.filter(function (r) { return r.section === 'Contact'; }).concat(rows.filter(function (r) { return r.section !== 'Contact'; }));
      var lines = [], html = [], last = null;
      var who = value('company') || name;
      var title = form.getAttribute('data-qf-title') || 'Quote request';
      var stamp = new Date().toLocaleString('en-US', { timeZone: 'America/Los_Angeles', dateStyle: 'medium', timeStyle: 'short' });
      rows.forEach(function (r) {
        if (r.picks) { data.append(r.name, r.picks.join(', ')); r.text = r.picks.join(', '); }
        if (!r.text) return;
        lines.push(r.label + ': ' + r.text);
        if (r.section && r.section !== last) {
          last = r.section;
          html.push('<p style="margin:28px 0 12px;padding-bottom:6px;border-bottom:1px solid #9aa1ab;font-size:12px;font-weight:bold;letter-spacing:1.5px;text-transform:uppercase">' + esc(r.section) + '</p>');
        }
        var val = esc(r.text).replace(/\n/g, '<br>');
        if (r.kind === 'email') val = '<a href="mailto:' + esc(r.text) + '">' + val + '</a>';
        if (r.kind === 'tel') val = '<a href="tel:' + esc(r.text.replace(/[^0-9+]/g, '')) + '">' + val + '</a>';
        if (r.picks) val = r.picks.map(esc).join('<br>');
        html.push('<p style="margin:0 0 14px"><b>' + esc(r.label.replace(/\?$/, '')) + '</b><br>' + val + '</p>');
      });
      ['date', 'location', 'headcount'].forEach(function (k) { if (!seen[k]) data.append(k, ''); });
      ['phone', 'company', 'heard'].forEach(function (k) { if (!data.has(k)) data.append(k, ''); });
      /* One coverage key for every request, whichever way it was answered. */
      if (!data.has('coverage')) data.append('coverage', spanDays >= 2 ? MULTI : '');
      var what = (spam ? '[Possible spam] ' : '') + title + ': ' + who;
      if (data.get('date')) what += ', ' + data.get('date');
      var facts = [data.get('date'), data.get('location'), data.get('headcount')].filter(Boolean).map(esc).join(' &nbsp;|&nbsp; ');
      data.append('subject', what);
      data.append('status', spam ? 'Possible spam' : 'New');
      data.append('spam_reason', spam);
      data.append('summary', lines.join('\n'));
      /* The same details laid out for the lead email: a headline, the key facts on one line, then labelled sections. */
      data.append('summary_html',
        '<div style="font-family:-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif;font-size:15px;line-height:1.5;max-width:640px">' +
        (spam ? '<p style="margin:0 0 14px;padding:10px 12px;border:1px solid #9aa1ab;font-size:14px"><b>Possible spam.</b> This request was flagged because the ' + esc(spam) + '. No auto-reply was sent. If it looks real, reply as usual.</p>' : '') +
        '<p style="margin:0 0 4px;font-size:12px;font-weight:bold;letter-spacing:1.5px;text-transform:uppercase;color:#3d8cf7">New ' + esc(title.toLowerCase()) + '</p>' +
        '<p style="margin:0 0 6px;font-size:24px;line-height:1.25;font-weight:bold">' + esc(who) + '</p>' +
        (facts ? '<p style="margin:0;font-size:15px">' + facts + '</p>' : '') +
        html.join('') +
        '<p style="margin:28px 0 0;padding-top:12px;border-top:1px solid #9aa1ab;font-size:13px">Received ' + esc(stamp) + ' from ' + esc(location.hostname.replace(/^www\./, '') + location.pathname) + '<br>Hit reply to answer ' + esc(name.split(/\s+/)[0]) + ' directly.</p>' +
        '</div>');
      data.append('first_name', name.split(/\s+/)[0]);
      data.append('form', kind);
      data.append('page', location.pathname);
      data.append('submitted', stamp);
      btn.disabled = true;
      btn.textContent = 'Sending...';
      fetch(HOOK, { method: 'POST', mode: 'no-cors', body: data })
        .then(function () { finish(name, email, spam); })
        .catch(fail);
    });
  });
})();
</script>

/* SCORM 1.2 bridge for the self-learning runtime (course.js). Works without an LMS too (then it does nothing).
   lesson_status: incomplete → completed when every block of the unit is marked done.
   suspend_data: this unit's done marks and notes (JSON, max 4096 characters as SCORM 1.2 allows). */
(function () {
  function findAPI(w) {
    for (var n = 0; w && n < 12; n++) { if (w.API) return w.API; if (w.parent === w) break; w = w.parent; }
    return null;
  }
  var api = findAPI(window) || (window.opener && findAPI(window.opener)) || null;
  window.MCSCORM = {
    start: function (data) {
      if (!api) return null;
      api.LMSInitialize('');
      var status = api.LMSGetValue('cmi.core.lesson_status');
      if (!status || status === 'not attempted') api.LMSSetValue('cmi.core.lesson_status', 'incomplete');
      var unitPrefix = data.unit ? ':' + data.unit + '.' : null;
      var finished = false;
      function finish() { if (!finished) { finished = true; api.LMSCommit(''); api.LMSFinish(''); } }
      window.addEventListener('pagehide', finish);
      window.addEventListener('beforeunload', finish);
      return {
        restore: function (store) {
          var raw = api.LMSGetValue('cmi.suspend_data');
          if (!raw) return;
          try { var o = JSON.parse(raw); for (var k in o) if (o.hasOwnProperty(k) && store.get(k) === null) store.set(k, o[k]); } catch (e) {}
        },
        save: function (store) {
          var o = {}, keys = store.keys();
          keys.forEach(function (k) { if (!unitPrefix || k.indexOf(unitPrefix) > -1 || k.indexOf('done|' + data.unit + '.') === 0) o[k] = store.get(k); });
          var s = JSON.stringify(o);
          if (s.length > 4096) {           // keep done marks, shorten notes
            keys.forEach(function (k) { if (k.indexOf('note|') === 0 && o[k]) { try { var n = JSON.parse(o[k]); n.text = n.text.slice(0, 300); o[k] = JSON.stringify(n); } catch (e) {} } });
            s = JSON.stringify(o);
            if (s.length > 4096) {          // still too long: keep only the done marks (notes stay in localStorage)
              keys.forEach(function (k) { if (k.indexOf('note|') === 0) delete o[k]; });
              s = JSON.stringify(o);
            }
          }
          api.LMSSetValue('cmi.suspend_data', s);
          api.LMSCommit('');
        },
        location: function (id) { api.LMSSetValue('cmi.core.lesson_location', id); },
        progress: function (complete, pct) {
          api.LMSSetValue('cmi.core.lesson_status', complete ? 'completed' : 'incomplete');
          api.LMSCommit('');
        }
      };
    }
  };
})();

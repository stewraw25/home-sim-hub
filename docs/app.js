document.addEventListener("click", function (e) {
  var b = e.target.closest("[data-filter]");
  if (b) {
    var g = b.closest("[data-filter-group]");
    if (!g) return;
    var target = b.getAttribute("data-filter");
    var attr = g.getAttribute("data-attr") || "data-cat";
    g.querySelectorAll("[data-filter]").forEach(function (btn) {
      btn.classList.toggle("is-active", btn === b);
      btn.setAttribute("aria-pressed", btn === b ? "true" : "false");
    });
    applyFilterGroups(g);
  }
  var p = e.target.closest("[data-room-preset]");
  if (p) {
    var vals = p.getAttribute("data-room-preset").split(",");
    var h = document.getElementById("rm-h"),
      w = document.getElementById("rm-w"),
      d = document.getElementById("rm-d");
    if (h && w && d) {
      h.value = vals[0];
      w.value = vals[1];
      d.value = vals[2];
      syncRoomFieldsFromMetres();
      updateRoomFit();
    }
  }
});

function roomVal(id) {
  return parseFloat((document.getElementById(id) || {}).value) || 0;
}
function roomChoice(name, fallback) {
  var el = document.querySelector('input[name="' + name + '"]:checked');
  return el ? el.value : fallback;
}

var M_TO_FT = 3.28084;

function roomUnits() {
  return roomChoice("rm-units", "m");
}

function metresFromFtIn(ftId, inId) {
  var ft = roomVal(ftId);
  var inch = roomVal(inId);
  return (ft + inch / 12) / M_TO_FT;
}

function splitFtIn(metres) {
  var totalFt = metres * M_TO_FT;
  var ft = Math.floor(totalFt + 1e-9);
  var inch = Math.round((totalFt - ft) * 12);
  if (inch === 12) {
    ft += 1;
    inch = 0;
  }
  return { ft: ft, inch: inch };
}

function fmtMeasure(metres, makerUnit) {
  var m = Math.round(metres * 100) / 100;
  var parts = splitFtIn(metres);
  var imperial = parts.ft + " ft" + (parts.inch ? " " + parts.inch + " in" : "");
  if (makerUnit === "ft") return imperial + " (" + m + " m)";
  return m + " m (" + imperial + ")";
}

function fmtEntered(metres) {
  return fmtMeasure(metres, roomUnits() === "ft" ? "ft" : "m");
}

function numberFieldProblem(id, label) {
  var el = document.getElementById(id);
  if (!el) return "";
  var raw = String(el.value == null ? "" : el.value).trim();
  if (raw === "") return "Enter " + label + ". A blank field is not treated as zero.";
  var n = Number(raw);
  if (!isFinite(n)) return label + " must be a number.";
  if (n <= 0) return label + " must be greater than zero.";
  if (el.min !== "" && n < Number(el.min)) {
    return label + " is below the range this checker accepts (" + el.min + ").";
  }
  if (el.max !== "" && n > Number(el.max)) {
    return label + " is above the range this checker accepts (" + el.max + ").";
  }
  return "";
}

function imperialProblems(prefix, dims, labels) {
  var problems = [];
  dims.forEach(function (dim, i) {
    var ft = document.getElementById(prefix + dim + "-ft");
    var inch = document.getElementById(prefix + dim + "-in");
    var ftRaw = ft ? String(ft.value || "").trim() : "";
    var inRaw = inch ? String(inch.value || "").trim() : "";
    if (ftRaw === "" && inRaw === "") {
      problems.push("Enter " + labels[i] + ". A blank field is not treated as zero.");
      return;
    }
    var ftN = ftRaw === "" ? 0 : Number(ftRaw);
    var inN = inRaw === "" ? 0 : Number(inRaw);
    if (!isFinite(ftN) || !isFinite(inN)) {
      problems.push(labels[i] + " must be a number of feet and inches.");
      return;
    }
    if (ftN < 0 || inN < 0) {
      problems.push(labels[i] + " must be greater than zero.");
      return;
    }
    if (inN > 11) problems.push(labels[i] + " inches must be from 0 to 11.");
    if (ft && ft.max !== "" && ftN > Number(ft.max)) {
      problems.push(labels[i] + " is above the range this checker accepts.");
    }
    if (ftN === 0 && inN === 0) problems.push(labels[i] + " must be greater than zero.");
  });
  return problems;
}

function metricProblems(ids, labels) {
  var problems = [];
  ids.forEach(function (id, i) {
    var problem = numberFieldProblem(id, labels[i]);
    if (problem) problems.push(problem);
  });
  return problems;
}

function showMeasureProblems(box, problems) {
  if (!box || !problems.length) return false;
  box.innerHTML =
    '<div class="fit-card fit-no"><strong>Check the measurements</strong> ' +
    problems.join(" ") +
    " Results use the units selected above. No fit is calculated until each required measurement is a usable number.</div>";
  return true;
}

function roomDimMetres(dim) {
  if (roomUnits() === "ft") return metresFromFtIn("rm-" + dim + "-ft", "rm-" + dim + "-in");
  return roomVal("rm-" + dim);
}

function syncRoomFieldsFromMetres() {
  ["h", "w", "d"].forEach(function (dim) {
    var el = document.getElementById("rm-" + dim);
    if (!el) return;
    var parts = splitFtIn(roomVal("rm-" + dim));
    var ftEl = document.getElementById("rm-" + dim + "-ft");
    var inEl = document.getElementById("rm-" + dim + "-in");
    if (ftEl) ftEl.value = parts.ft;
    if (inEl) inEl.value = parts.inch;
  });
}

function syncRoomFieldsFromImperial() {
  ["h", "w", "d"].forEach(function (dim) {
    var el = document.getElementById("rm-" + dim);
    if (!el) return;
    var m = metresFromFtIn("rm-" + dim + "-ft", "rm-" + dim + "-in");
    el.value = (Math.round(m * 100) / 100).toFixed(2);
  });
}

function applyRoomUnitPanels() {
  var unit = roomUnits();
  document.querySelectorAll("[data-unit-panel]").forEach(function (panel) {
    panel.hidden = panel.getAttribute("data-unit-panel") !== unit;
  });
}

function updateRoomFit() {
  var box = document.getElementById("room-fit-results");
  if (!box) return;
  var roomProblems = roomUnits() === "ft"
    ? imperialProblems("rm-", ["h", "w", "d"], ["ceiling height", "room width", "room depth"])
    : metricProblems(["rm-h", "rm-w", "rm-d"], ["Ceiling height in metres", "Room width in metres", "Room depth in metres"]);
  if (showMeasureProblems(box, roomProblems)) {
    var reco = document.getElementById("bay-reco");
    if (reco) {
      reco.innerHTML = '<p class="room-measure-note">The launch-monitor suggestion waits until each room measurement is a usable number.</p>';
    }
    return;
  }
  var h = roomDimMetres("h");
  var w = roomDimMetres("w");
  var d = roomDimMetres("d");
  var swing = roomChoice("rm-swing", "driver");
  var mon = roomChoice("rm-monitor", "either");
  var hands = roomChoice("rm-hands", "one");

  // Official figures already cited on the room size guide (metres), SkyTrak plan-your-space re-read 30 Nov 2026:
  // SkyTrak 9 ft / 10 ft ceiling (2.74 / 3.05 m); 10 ft typically ample, many golfers say 9 ft is enough. Rapsodo 9 ft may suit ~5 ft 8 in, taller may need 10–11 ft.
  // Garmin R10: 1.8–2.4 m behind + at least 2.4 m ball flight.
  // Rapsodo MLM2PRO official FAQ fetched 30 Nov 2026: 7.5 ft behind the ball, at least 8 ft to the net, a little more than 15 ft (~4.57 m+) total indoors.
  // SkyTrak generally suggests 12 ft (3.66 m) width for a more spacious feel;
  //   add 1–2 ft (0.30–0.61 m) if left- and right-handed golfers share the bay;
  //   from SkyTrak's experience, a 17 ft (5.18 m) room depth offers a comfortable and spacious setting.
  // The official SkyTrak page no longer states a 10 x 10 ft minimum unobstructed area, and Studio product columns are not used as a general bay figure.
  var extraW = hands === "both" ? 0.3 : 0;

  var ceilCls, ceilNote;
  if (h >= 3.05) {
    ceilCls = "fit-ok";
    ceilNote = "Meets SkyTrak's 10 ft (3.05 m) ample clearance figure, measured from the top of the hitting mat.";
  } else if (h >= 2.74) {
    ceilCls = "fit-warn";
    ceilNote = "Meets the 9 ft (2.74 m) figure discussed by SkyTrak and Rapsodo. Rapsodo says 9 ft may suit golfers around 5 ft 8 in and under, while taller players may need 3.05 m or more. Do a slow swing test from the mat.";
  } else {
    ceilCls = "fit-no";
    ceilNote = "Under 2.74 m (9 ft): a full driver swing may hit the ceiling, a beam or a garage door track.";
  }
  if (swing === "irons") {
    ceilNote += " Official published heights are given for a driver. We do not have a separate iron-only figure, so do a slow iron or wedge swing from the planned tee as well.";
  } else {
    ceilNote += " Confirm with a slow driver swing from the planned tee.";
  }

  var widthOk = w >= 3.66 + extraW;
  var widthNote;
  var widthCls;
  if (widthOk) {
    widthCls = "fit-ok";
    widthNote = "Meets SkyTrak's generally suggested 12 ft (3.66 m) width for a more spacious feel, from the official plan-your-space page re-read 30 Nov 2026";
  } else {
    widthCls = "fit-warn";
    widthNote = "Under SkyTrak's generally suggested 12 ft (3.66 m) width for a more spacious feel, from the official plan-your-space page re-read 30 Nov 2026. That official page no longer states a 10 x 10 ft minimum unobstructed area";
  }
  if (hands === "both") {
    widthNote += ". SkyTrak suggests adding 1 to 2 ft (0.30 to 0.61 m) if left- and right-handed golfers share the bay; this check adds 0.30 m.";
  } else {
    widthNote += ".";
  }

  var radarCls, radarNote;
  if (d >= 4.8 && widthOk) {
    radarCls = "fit-ok";
    radarNote = "Depth meets the Garmin R10 layout (1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight) and Rapsodo's official 'little more than 15 ft' (~4.57 m+) indoor total (FAQ fetched 30 Nov 2026).";
  } else if (d >= 4.57) {
    radarCls = "fit-warn";
    radarNote = "Meets or is close to Rapsodo's official 'little more than 15 ft' (~4.57 m+) indoor total (FAQ fetched 30 Nov 2026). Check the exact net or screen clearance and the 1.8 to 2.4 m Garmin R10 needs behind the tee, plus at least 2.4 m of ball flight.";
  } else {
    radarCls = "fit-no";
    radarNote = "Under a little more than 15 ft (~4.57 m) depth: tight for the official Rapsodo MLM2PRO indoor total (FAQ fetched 30 Nov 2026). A beside-the-ball camera unit does not need that space behind the golfer.";
  }

  var camCls, camNote;
  if (d >= 5.18 && widthOk) {
    camCls = "fit-ok";
    camNote = "Meets SkyTrak's official 17 ft (5.18 m) comfortable room depth, from SkyTrak's experience, and the generally suggested 12 ft of width, re-read 30 Nov 2026. You still need ball-to-screen space and the screen maker's gap behind the fabric.";
  } else if (d >= 3.66) {
    camCls = "fit-warn";
    camNote = "Shorter than SkyTrak's official 17 ft (5.18 m) comfortable room depth, from SkyTrak's experience, re-read 30 Nov 2026. A compact net plus a beside-the-ball camera unit may still fit if each official monitor and net or screen figure is met on its own. Measure the swing carefully.";
  } else {
    camCls = "fit-warn";
    camNote = "Well short of SkyTrak's official 17 ft (5.18 m) comfortable room depth, from SkyTrak's experience, re-read 30 Nov 2026. Check whether a full swing clears the walls, and compare each official monitor and net or screen figure on its own, before you install a net or enclosure.";
  }

  var bayCls, bayNote;
  if (d >= 5.18 && widthOk && h >= 2.74) {
    bayCls = "fit-ok";
    bayNote = "Meets SkyTrak's official 17 ft (5.18 m) comfortable room depth, from SkyTrak's experience, and the generally suggested 12 ft of width, subject to the official 9 or 10 ft ceiling wording, re-read 30 Nov 2026.";
  } else {
    bayCls = "fit-warn";
    bayNote = "Smaller than SkyTrak's official 17 ft (5.18 m) comfortable room depth, from SkyTrak's experience, re-read 30 Nov 2026. A compact net plus a beside-the-ball camera unit may fit more easily if each official figure is met on its own.";
  }

  var cards = [
    '<div class="fit-card ' + ceilCls + '"><strong>Ceiling (' + fmtEntered(h) + ")</strong>" + ceilNote + "</div>",
    '<div class="fit-card ' + widthCls + '"><strong>Width (' + fmtEntered(w) + ")</strong>" + widthNote + "</div>",
  ];
  if (mon === "radar" || mon === "either") {
    cards.push('<div class="fit-card ' + radarCls + '"><strong>Behind-the-ball radar (depth ' + fmtEntered(d) + ")</strong>" + radarNote + "</div>");
  }
  if (mon === "camera" || mon === "either") {
    cards.push('<div class="fit-card ' + camCls + '"><strong>Beside-the-ball camera (depth ' + fmtEntered(d) + ")</strong>" + camNote + "</div>");
  }
  if (mon === "camera" || mon === "either") {
    cards.push('<div class="fit-card ' + bayCls + '"><strong>Full projected enclosure</strong>' + bayNote + "</div>");
  }
  var note = '<p class="room-measure-note">Conversions use 1 m = 3.28084 ft and are ours, not the maker\'s. Official figures in the notes use the maker\'s original unit first.</p>';
  box.innerHTML = note + cards.join("");
}

document.addEventListener("input", function (e) {
  if (!e.target) return;
  var id = e.target.id || "";
  if (id === "rm-h" || id === "rm-w" || id === "rm-d") {
    syncRoomFieldsFromMetres();
    updateRoomFit();
  }
  if (/-ft$|-in$/.test(id) && id.indexOf("rm-") === 0) {
    syncRoomFieldsFromImperial();
    updateRoomFit();
  }
  if (e.target.name === "rm-swing" || e.target.name === "rm-monitor" || e.target.name === "rm-hands") updateRoomFit();
  if (e.target.closest && e.target.closest("#budget-calculator")) updateBudget();
});
document.addEventListener("change", function (e) {
  if (!e.target) return;
  if (e.target.name === "rm-units") {
    if (e.target.value === "ft") syncRoomFieldsFromMetres();
    else syncRoomFieldsFromImperial();
    applyRoomUnitPanels();
    updateRoomFit();
  }
  if (e.target.name === "rm-swing" || e.target.name === "rm-monitor" || e.target.name === "rm-hands") updateRoomFit();
  if (e.target.closest && e.target.closest("#budget-calculator")) updateBudget();
});
if (document.getElementById("room-fit-results")) {
  syncRoomFieldsFromMetres();
  applyRoomUnitPanels();
  updateRoomFit();
}

document.addEventListener("click", function (e) {
  if (e.target && e.target.id === "print-checklist") {
    e.preventDefault();
    window.print();
  }
});

function money(n) {
  return "£" + n.toLocaleString("en-GB", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}

function renderBudget() {
  var mount = document.getElementById("budget-groups");
  var dataEl = document.getElementById("budget-data");
  if (!mount || !dataEl) return;
  var items;
  try {
    items = JSON.parse(dataEl.textContent || "[]");
  } catch (err) {
    mount.innerHTML = "<p>The price list could not be read. Refresh the page or use the example baskets above.</p>";
    return;
  }
  var root = document.getElementById("budget-calculator");
  var allow = ((root && root.getAttribute("data-budget-cats")) || "").split(",").map(function (s) { return s.trim(); }).filter(Boolean);
  if (allow.length) {
    items = items.filter(function (item) { return allow.indexOf(item.cat) !== -1; });
  }
  var groups = [];
  var order = [];
  items.forEach(function (item) {
    var key = item.cat;
    if (!groups[key]) {
      groups[key] = { label: item.cat_label || item.cat, items: [] };
      order.push(key);
    }
    groups[key].items.push(item);
  });
  var html = [];
  order.forEach(function (key) {
    var g = groups[key];
    html.push('<fieldset class="budget-group"><legend>' + g.label + "</legend>");
    g.items.forEach(function (item) {
      var id = "bud-" + item.slug;
      var price = parseFloat(item.price);
      html.push(
        '<label class="budget-item" for="' +
          id +
          '"><input type="checkbox" id="' +
          id +
          '" data-budget-price="' +
          item.price +
          '" data-budget-name="' +
          item.name.replace(/"/g, "&quot;") +
          '"> <span>' +
          item.name +
          "</span> <span class=\"budget-price\">" +
          money(price) +
          "</span></label>"
      );
    });
    html.push("</fieldset>");
  });
  mount.innerHTML = html.join("");
  updateBudget();
}

function updateBudget() {
  var out = document.getElementById("budget-total");
  if (!out) return;
  var chosen = [];
  var total = 0;
  document.querySelectorAll("#budget-calculator input[type=checkbox]:checked").forEach(function (cb) {
    var price = parseFloat(cb.getAttribute("data-budget-price")) || 0;
    total += price;
    chosen.push((cb.getAttribute("data-budget-name") || "Item") + " (" + money(price) + ")");
  });
  if (!chosen.length) {
    out.innerHTML = "<strong>Total:</strong> £0.00 — select items to add them up. This is a dated snapshot, not a live quote.";
    return;
  }
  out.innerHTML =
    "<strong>Total: " +
    money(total) +
    "</strong> for " +
    chosen.length +
    " item" +
    (chosen.length === 1 ? "" : "s") +
    ". Prices checked on the date shown on this page; they can change, and software, delivery and a computer or tablet are not included.<br><span class=\"small\">" +
    chosen.join("; ") +
    "</span>";
}

if (document.getElementById("budget-groups")) renderBudget();

function applyFilterGroups(group) {
  var targetSel = group.getAttribute("data-target") || "main";
  var scope = document.querySelector(targetSel);
  if (!scope) return;
  var groups = document.querySelectorAll('[data-filter-group][data-target="' + targetSel + '"]');
  if (!groups.length) groups = [group];
  var filters = [];
  groups.forEach(function (g) {
    var active = g.querySelector("[data-filter].is-active");
    filters.push({
      attr: g.getAttribute("data-attr") || "data-cat",
      val: active ? active.getAttribute("data-filter") : "all",
    });
  });
  var selector = [];
  filters.forEach(function (f) {
    selector.push("[" + f.attr + "]");
  });
  scope.querySelectorAll(selector.join(",")).forEach(function (el) {
    var show = filters.every(function (f) {
      if (f.val === "all") return true;
      var vals = (el.getAttribute(f.attr) || "").split(/\s+/);
      return vals.indexOf(f.val) !== -1;
    });
    el.classList.toggle("is-hidden", !show);
  });
}

document.addEventListener("click", function (e) {
  var sortBtn = e.target.closest(".sort-btn");
  if (!sortBtn) return;
  var table = sortBtn.closest("table");
  var th = sortBtn.closest("th");
  if (!table || !th) return;
  var key = sortBtn.getAttribute("data-sort");
  var type = sortBtn.getAttribute("data-type") || "text";
  var tbody = table.tBodies[0];
  if (!tbody || !key) return;
  var current = th.getAttribute("aria-sort");
  var dir = current === "ascending" ? "desc" : "asc";
  table.querySelectorAll("th[aria-sort]").forEach(function (h) {
    h.removeAttribute("aria-sort");
  });
  th.setAttribute("aria-sort", dir === "asc" ? "ascending" : "descending");
  var rows = Array.prototype.slice.call(tbody.rows);
  rows.sort(function (a, b) {
    var av = a.getAttribute("data-" + key) || "";
    var bv = b.getAttribute("data-" + key) || "";
    var cmp;
    if (type === "number") {
      cmp = (parseFloat(av) || 0) - (parseFloat(bv) || 0);
    } else {
      cmp = av.toString().toLowerCase().localeCompare(bv.toString().toLowerCase(), "en-GB");
    }
    return dir === "asc" ? cmp : -cmp;
  });
  rows.forEach(function (row) {
    tbody.appendChild(row);
  });
});

function searchBase() {
  var scripts = document.getElementsByTagName("script");
  for (var i = 0; i < scripts.length; i++) {
    var src = scripts[i].getAttribute("src") || "";
    if (src.indexOf("app.js") !== -1) {
      return src.replace(/\/app\.js(\?.*)?$/, "");
    }
  }
  return "";
}

function normaliseQuery(q) {
  return (q || "").replace(/\s+/g, " ").trim().toLowerCase();
}

function pageMatches(page, q) {
  if (!q) return false;
  var hay = [page.title, page.short, page.description, page.excerpt]
    .join(" ")
    .toLowerCase();
  return hay.indexOf(q) !== -1;
}

function runSiteSearch() {
  var status = document.getElementById("search-status");
  var list = document.getElementById("search-results");
  if (!status || !list) return;
  var input = document.getElementById("search-q") || document.getElementById("site-q");
  var params = new URLSearchParams(window.location.search);
  var q = normaliseQuery(input && input.value ? input.value : params.get("q") || "");
  if (input && params.get("q") && !input.value) input.value = params.get("q");
  var header = document.getElementById("site-q");
  if (header && q && !header.value) header.value = input ? input.value : params.get("q");
  if (!q) {
    status.textContent = "Enter a search to see matching pages.";
    list.innerHTML = "";
    return;
  }
  status.textContent = "Searching…";
  var base = searchBase();
  fetch(base + "/search-index.json")
    .then(function (res) {
      if (!res.ok) throw new Error("index missing");
      return res.json();
    })
    .then(function (data) {
      var pages = (data && data.pages) || [];
      var hits = pages.filter(function (p) {
        return pageMatches(p, q);
      });
      status.textContent =
        hits.length === 0
          ? "No matching pages. Try a shorter word, or browse the sitemap."
          : hits.length === 1
            ? "1 matching page."
            : hits.length + " matching pages.";
      list.innerHTML = hits
        .map(function (p) {
          var href = (data.base || base) + p.url;
          var desc = p.description || p.excerpt || "";
          return (
            "<li><a href=\"" +
            href +
            "\">" +
            p.title.replace(/</g, "&lt;") +
            "</a><p>" +
            desc.replace(/</g, "&lt;") +
            "</p></li>"
          );
        })
        .join("");
    })
    .catch(function () {
      status.textContent = "The search index could not be loaded. Use the sitemap to browse.";
      list.innerHTML = "";
    });
}

document.addEventListener("DOMContentLoaded", function () {
  if (document.getElementById("search-results")) runSiteSearch();
});

function siteHref(path) {
  return searchBase() + path;
}

function throwDistances() {
  var out = document.getElementById("throw-out");
  var input = document.getElementById("throw-width");
  if (!out || !input) return;
  var raw = String(input.value == null ? "" : input.value).trim();
  var w = Number(raw);
  if (raw === "" || !isFinite(w) || w < 1 || w > 5) {
    out.innerHTML = "<p>Enter an image width from 1 to 5 metres. A blank, zero or out-of-range width is not used. Distances below are lens-to-image metres, with feet alongside.</p>";
    return;
  }
  function metres(n) {
    return n.toFixed(2) + " m (" + (n * M_TO_FT).toFixed(1) + " ft)";
  }
  // Official ratios already cited on the projector pages:
  // BenQ TH671ST / AH700ST 0.69–0.83; Optoma GT1080HDR 0.49:1.
  out.innerHTML =
    "<div class=\"fit-card\"><strong>BenQ TH671ST and AH700ST (0.69 to 0.83)</strong>" +
    metres(w * 0.69) + " to " + metres(w * 0.83) +
    " from the screen.</div>" +
    "<div class=\"fit-card\"><strong>Optoma GT1080HDR (0.49:1)</strong>" +
    metres(w * 0.49) +
    " from the screen.</div>" +
    "<p class=\"small\">These are lens-to-image distances from official throw ratios, not a room-depth total. Confirm the current official manual before you drill.</p>";
}

function quizVal(name) {
  var el = document.querySelector('input[name="' + name + '"]:checked');
  return el ? el.value : "";
}

function quizItem(path, title, note) {
  return (
    "<a class=\"card tile\" href=\"" +
    siteHref(path) +
    "\"><div><h3>" +
    title +
    "</h3><p>" +
    note +
    "</p></div><span class=\"tile-cta\">Open guide &rarr;</span></a>"
  );
}

function runGuideQuiz() {
  var box = document.getElementById("qz-results");
  if (!box) return;
  var sport = quizVal("qz-sport");
  if (!sport) {
    box.innerHTML = "<p>Choose golf or sim racing first.</p>";
    return;
  }
  var items = [];
  if (sport === "golf") {
    var room = quizVal("qz-room");
    var catcher = quizVal("qz-catch");
    var budget = quizVal("qz-budget");
    items.push(quizItem("/golf/planning-a-home-golf-simulator/", "Planning order", "Measure the room first, then the monitor type, then a net or enclosure."));
    items.push(quizItem("/golf/beginner-setup-checklist/", "Beginner set-up checklist", "A first-bay order you can tick off in this browser."));
    items.push(quizItem("/golf/room-size-guide/", "Room size guide", "Official ceiling, width and depth figures, plus the room-size checker."));
    items.push(quizItem("/golf/golf-bay-calculator/", "Golf bay calculator", "Enter ceiling, width and depth against official maker figures."));
    if (room === "garage") {
      items.push(quizItem("/golf/garage-room-fit-checker/", "Garage fit checker", "Enter your garage dimensions and get a fit verdict."));
      items.push(quizItem("/golf/garage-golf-simulator-setups-uk/", "Garage setups UK", "Single vs double garage planning guide."));
      items.push(quizItem("/golf/garage-golf-simulator/", "Garage golf simulator", "Door tracks, opening the door, and garage-bay baskets."));
    } else if (room === "spare") {
      items.push(quizItem("/golf/golf-simulator-small-rooms/", "Small rooms and spare rooms", "Working near official 9 to 10 ft ceiling figures and the generally suggested 12 ft of width."));
      items.push(quizItem("/golf/garage-vs-spare-room-vs-loft/", "Garage, spare room or loft", "A side-by-side of the three room types."));
    } else if (room === "loft") {
      items.push(quizItem("/golf/garage-vs-spare-room-vs-loft/", "Garage, spare room or loft", "What to measure in a loft, without invented hatch or loading figures."));
      items.push(quizItem("/golf/golf-simulator-ceiling-height/", "Ceiling height", "Measure from the mat to the lowest point on the slope."));
    } else if (room === "garden") {
      items.push(quizItem("/golf/garden-room-golf-simulator-uk/", "Garden room planning UK", "Size, planning permission, electrics and insulation."));
      items.push(quizItem("/golf/golf-simulator-garden-room/", "Garden room basics", "A separate setting from a garage or a spare room."));
    } else {
      items.push(quizItem("/golf/garage-vs-spare-room-vs-loft/", "Garage, spare room or loft", "Compare the three indoor settings before you measure."));
    }
    if (catcher === "net") {
      items.push(quizItem("/golf/golf-net-vs-impact-screen/", "Net vs impact screen", "A practice net is enough for shot numbers without a projector."));
      items.push(quizItem("/golf/golf-simulators-under-1000/", "Simulators under £1,000", "Dated net-and-monitor baskets with no projector."));
    } else if (catcher === "screen") {
      items.push(quizItem("/golf/golf-net-vs-impact-screen/", "Net vs impact screen", "What an impact screen adds, and the projector it needs."));
      items.push(quizItem("/golf/projector-throw-ratio-and-room-depth/", "Throw ratio and room depth", "Official short-throw distances for listed screen widths."));
      items.push(quizItem("/golf/screen-and-throw-calculator/", "Screen and throw calculator", "Listed screen sizes and official BenQ and Optoma throw ratios."));
      items.push(quizItem("/golf/viewing-distance-planner/", "Viewing distance planner", "Official standing distance from the screen, not projector throw."));
    } else {
      items.push(quizItem("/golf/enclosure-vs-open-bay/", "Enclosure vs open bay", "A framed enclosure compared with a net or cage."));
    }
    items.push(quizItem("/golf/budget-builder/", "Dated budget builder", "Add up dated hardware and official software prices."));
    items.push(quizItem("/golf/first-year-cost-planner/", "First-year cost planner", "Hardware in pounds, official software in the published currency."));
    if (budget === "1000") {
      items.push(quizItem("/golf/golf-simulators-under-1000/", "Simulators under £1,000", "Four dated net-and-monitor baskets. Projected bays sat above this band."));
    } else if (budget === "2500") {
      items.push(quizItem("/golf/golf-simulators-under-2500/", "Simulators under £2,500", "The next band, including some projected set-ups."));
    } else if (budget === "more") {
      items.push(quizItem("/golf/budget-golf-simulator-builds/", "Budget builds", "Including enclosure bays that added up above £2,500."));
    }
    items.push(quizItem("/golf/golf-simulator-for-beginners/", "Golf simulator for beginners", "A first-bay order of work."));
  } else {
    var rig = quizVal("qz-rig");
    var display = quizVal("qz-display");
    items.push(quizItem("/racing/sim-racing-for-beginners/", "Sim racing for beginners", "A first-rig order of work."));
    items.push(quizItem("/racing/sim-racing-room-size/", "Sim racing room size", "Official footprints, doorway checks and monitor-stand height."));
    items.push(quizItem("/racing/room-fit-checker/", "Racing room fit checker", "Compare a measured floor with official Playseat and Next Level Racing footprints."));
    items.push(quizItem("/racing/seating-and-pedal-planner/", "Seating and pedal planner", "Official footprints and pedal-force notes, with no invented seating angle."));
    if (rig === "stand") {
      items.push(quizItem("/racing/wheel-stands-vs-cockpits/", "Wheel stands vs cockpits", "A stand uses your own chair and a smaller floor footprint."));
    } else if (rig === "fold") {
      items.push(quizItem("/racing/wheel-stands-vs-cockpits/", "Wheel stands vs cockpits", "Folding seats and foldable cockpits, with official footprints."));
      items.push(quizItem("/racing/next-level-racing-vs-playseat/", "Next Level Racing vs Playseat", "The Challenge seat and F-GT compared from official pages."));
    } else if (rig === "cockpit") {
      items.push(quizItem("/racing/cockpits-and-rigs/", "Cockpits and rigs", "Listed frames, seats and monitor stands."));
      items.push(quizItem("/racing/wheel-stands-vs-cockpits/", "Wheel stands vs cockpits", "When a full frame is the larger option."));
    } else {
      items.push(quizItem("/racing/wheel-stands-vs-cockpits/", "Wheel stands vs cockpits", "Start here if you have not chosen a format."));
    }
    if (display === "triple") {
      items.push(quizItem("/racing/monitors-triple-screens-vr/", "Monitors, triples and VR", "The Elite stand is officially for three screens from 21 to 43 inches."));
    } else if (display === "vr") {
      items.push(quizItem("/racing/monitors-triple-screens-vr/", "Monitors, triples and VR", "Official PlayStation VR2 requirements, including a PS5."));
    } else {
      items.push(quizItem("/racing/monitors-triple-screens-vr/", "Monitors, triples and VR", "Single monitors, triples and VR, from official and listed facts."));
    }
    items.push(quizItem("/racing/sim-racing-budget-tiers/", "Budget tiers", "Dated rig-and-wheel baskets, with later display add-ons labelled separately."));
  }
  // De-duplicate by href
  var seen = {};
  var html = [];
  items.forEach(function (item) {
    if (!seen[item]) {
      seen[item] = true;
      html.push(item);
    }
  });
  box.innerHTML = "<div class=\"cards three\">" + html.join("") + "</div>";
}

document.addEventListener("change", function (e) {
  if (!e.target || e.target.name !== "qz-sport") return;
  document.querySelectorAll("[data-quiz-pane]").forEach(function (pane) {
    pane.hidden = pane.getAttribute("data-quiz-pane") !== e.target.value;
  });
});

document.addEventListener("click", function (e) {
  if (e.target && e.target.id === "throw-go") throwDistances();
  if (e.target && e.target.id === "qz-go") runGuideQuiz();
});

document.addEventListener("DOMContentLoaded", function () {
  if (document.getElementById("throw-width")) {
    document.getElementById("throw-width").addEventListener("keydown", function (e) {
      if (e.key === "Enter") {
        e.preventDefault();
        throwDistances();
      }
    });
  }
});


function escapeHtml(s) {
  return String(s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function moneyIn(amount, currency) {
  var n = Number(amount);
  if (isNaN(n)) n = 0;
  var symbol = currency === "USD" ? "$" : "£";
  return symbol + n.toLocaleString("en-GB", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}

function renderBayBudget() {
  var root = document.getElementById("bay-budget");
  var dataEl = document.getElementById("budget-data");
  var grid = document.getElementById("bay-budget-grid");
  var out = document.getElementById("bay-budget-total");
  if (!root || !dataEl || !grid || !out) return;
  var items;
  try {
    items = JSON.parse(dataEl.textContent || "[]");
  } catch (err) {
    out.textContent = "The price list could not be read. Refresh the page or use the dated baskets on the budget builds guide.";
    return;
  }
  var groups = [
    { key: "monitor", label: "Launch monitor", cats: ["launch-monitor"] },
    { key: "stop", label: "Net, screen or enclosure", cats: ["net", "screen", "enclosure"] },
    { key: "mat", label: "Hitting mat", cats: ["mat"] },
    { key: "projector", label: "Projector", cats: ["projector"] },
    { key: "software", label: "Software or credits", cats: ["software"] }
  ];
  function optionsFor(cats) {
    var html = '<option value="">None — skip this part</option>';
    items.forEach(function (item) {
      if (cats.indexOf(item.cat) === -1) return;
      html +=
        '<option value="' +
        escapeHtml(item.slug) +
        '">' +
        escapeHtml(item.name) +
        " (" +
        moneyIn(item.price, item.currency || "GBP") +
        (item.currency === "USD" ? " USD" : "") +
        ")</option>";
    });
    return html;
  }
  var html = [];
  groups.forEach(function (g) {
    html.push(
      '<div><label for="bb-' +
        g.key +
        '">' +
        escapeHtml(g.label) +
        '</label><select id="bb-' +
        g.key +
        '" data-bb-group="' +
        g.key +
        '">' +
        optionsFor(g.cats) +
        "</select></div>"
    );
  });
  grid.innerHTML = html.join("");
  function bySlug(slug) {
    for (var i = 0; i < items.length; i++) {
      if (items[i].slug === slug) return items[i];
    }
    return null;
  }
  function update() {
    var chosen = [];
    groups.forEach(function (g) {
      var sel = document.getElementById("bb-" + g.key);
      if (!sel || !sel.value) return;
      var item = bySlug(sel.value);
      if (item) chosen.push(item);
    });
    if (!chosen.length) {
      out.innerHTML =
        "<p><strong>No items selected.</strong> Choose parts to add them up. Each figure is a dated snapshot or an official price we have recorded, not a live quote. Software in US dollars is not converted to sterling. Delivery and a computer or tablet are not included.</p>";
      return;
    }
    var gbp = 0;
    var usd = 0;
    var lines = '<ul class="bay-budget-lines">';
    chosen.forEach(function (item) {
      var cur = item.currency || "GBP";
      var price = parseFloat(item.price) || 0;
      if (cur === "USD") usd += price;
      else gbp += price;
      lines +=
        "<li><span class=\"bb-name\">" +
        escapeHtml(item.name) +
        '</span><span class="bb-price">' +
        moneyIn(price, cur) +
        (cur === "USD" ? " USD" : "") +
        (item.period ? " (" + escapeHtml(item.period) + ")" : "") +
        '</span><span class="bb-src">Checked ' +
        escapeHtml(item.checked || "on the date recorded on this site") +
        ". Source: " +
        escapeHtml(item.source || "Dated record on this site") +
        "." +
        (item.note ? " " + escapeHtml(item.note) : "") +
        "</span></li>";
    });
    lines += "</ul>";
    var summary = "<p><strong>Hardware and sterling software: " + moneyIn(gbp, "GBP") + "</strong>";
    if (usd > 0) {
      summary +=
        " plus <strong>" +
        moneyIn(usd, "USD") +
        " USD</strong> of official software prices we have not converted to sterling.";
    }
    summary +=
      " Figures are dated snapshots, not live quotes. They exclude delivery and a computer or tablet. Nothing is sent off this page.</p>";
    out.innerHTML = summary + lines;
  }
  grid.querySelectorAll("select").forEach(function (sel) {
    sel.addEventListener("change", update);
  });
  update();
}

if (document.getElementById("bay-budget")) renderBayBudget();


/* 28 Dec 2026: golf bay calculator recommendation (only on pages with #bay-reco). */
function updateBayReco() {
  var out = document.getElementById("bay-reco");
  if (!out || !document.getElementById("room-checker")) return;
  var roomProblems = roomUnits() === "ft"
    ? imperialProblems("rm-", ["h", "w", "d"], ["ceiling height", "room width", "room depth"])
    : metricProblems(["rm-h", "rm-w", "rm-d"], ["Ceiling height in metres", "Room width in metres", "Room depth in metres"]);
  if (roomProblems.length) {
    out.innerHTML = '<p class="room-measure-note">The launch-monitor suggestion waits until each room measurement is a usable number.</p>';
    return;
  }
  var h = roomDimMetres("h");
  var w = roomDimMetres("w");
  var d = roomDimMetres("d");
  var swing = roomChoice("rm-swing", "driver");
  var golfer = roomChoice("rm-golfer", "unknown");
  var hands = roomChoice("rm-hands", "one");
  var needW = 3.66 + (hands === "both" ? 0.3 : 0);
  var radarDepth = 4.57; // Rapsodo official MLM2PRO FAQ: a little more than 15 ft total indoors (30 Nov 2026)
  var garminDepth = 4.2; // Garmin R10: 1.8 m behind the tee + at least 2.4 m ball flight
  var cls, title, text;
  var widthOk = w >= needW;
  if (d >= radarDepth) {
    cls = "fit-ok";
    title = "Either type can fit on depth";
    text = "Your depth of " + fmtEntered(d) + " meets Rapsodo's official total of a little more than 15 ft (about 4.57 m) for a behind-the-ball radar unit, so a radar unit behind the ball or a camera unit beside the ball can both fit on depth.";
  } else if (d >= garminDepth) {
    cls = "fit-warn";
    title = "Radar only at the shorter official layout; camera side-mounted is safer on depth";
    text = "Your depth of " + fmtEntered(d) + " meets the Garmin R10 layout of 1.8 m behind the tee plus at least 2.4 m of ball flight, but not Rapsodo's official total of a little more than 15 ft (about 4.57 m). A beside-the-ball camera unit does not need that space behind the golfer.";
  } else {
    cls = widthOk ? "fit-warn" : "fit-no";
    title = "Camera side-mounted launch monitor suits this depth better";
    text = "Your depth of " + fmtEntered(d) + " is less than the official radar layouts (Garmin R10 about 4.2 m at its shortest, Rapsodo a little more than 15 ft, about 4.57 m). A beside-the-ball camera unit, such as the Garmin R50 at about 0.5 m to the side of the tee, does not need room behind the golfer.";
  }
  if (!widthOk) {
    text += " Width of " + fmtEntered(w) + " is under SkyTrak's generally suggested " + (hands === "both" ? "12 ft plus 1 ft for left- and right-handed golfers" : "12 ft (3.66 m)") + ", which matters most for a side-mounted unit.";
  }
  var swingText = "";
  if (swing === "driver") {
    if (h < 2.74) {
      swingText = "Ceiling " + fmtEntered(h) + " is under 9 ft (2.74 m), so a full driver swing may hit the ceiling, a beam or a door track.";
    } else if (golfer === "taller" && h < 3.05) {
      swingText = "Ceiling " + fmtEntered(h) + " is between 9 and 10 ft. Rapsodo says taller golfers than about 5 ft 8 in may need 10 or 11 ft, so do a slow driver swing test.";
    } else if (h < 3.05) {
      swingText = "Ceiling " + fmtEntered(h) + " meets the 9 ft (2.74 m) figure many golfers say is enough. Do a slow driver swing test from the mat.";
    } else {
      swingText = "Ceiling " + fmtEntered(h) + " meets SkyTrak's 10 ft (3.05 m) figure for typically ample clearance.";
    }
  } else {
    swingText = "For irons and wedges only, the driver ceiling figures are a cautious guide. Still check the ceiling with a slow swing from the mat.";
  }
  out.innerHTML = '<div class="fit-card ' + cls + '"><strong>Suggested launch monitor type: ' + title + "</strong> " + text + "</div>" +
    '<div class="fit-card ' + (swing === "driver" && h < 2.74 ? "fit-no" : "fit-ok") + '"><strong>Swing clearance</strong> ' + swingText + "</div>";
}

/* 28 Dec 2026: budget build configurator. */
var bcState = { hobby: "golf", tier: null };
function bcData() {
  var el = document.getElementById("bc-data");
  try { return el ? JSON.parse(el.textContent) : null; } catch (e) { return null; }
}
function bcRenderTiers() {
  var data = bcData();
  var wrap = document.getElementById("bc-tiers");
  if (!data || !wrap) return;
  var tiers = data[bcState.hobby] || [];
  if (!bcState.tier || !tiers.some(function (t) { return t.id === bcState.tier; })) bcState.tier = tiers.length ? tiers[0].id : null;
  wrap.innerHTML = tiers.map(function (t) {
    var on = t.id === bcState.tier;
    return '<button type="button" class="preset-btn bc-tier' + (on ? " is-active" : "") + '" data-bc-tier="' + t.id + '" aria-pressed="' + (on ? "true" : "false") + '"><span>' + t.band + '</span><small>' + t.name + "</small></button>";
  }).join("");
  bcRenderResult();
}
function bcRenderResult() {
  var data = bcData();
  var out = document.getElementById("bc-result");
  if (!data || !out) return;
  var tier = (data[bcState.hobby] || []).filter(function (t) { return t.id === bcState.tier; })[0];
  if (!tier) return;
  var rows = tier.items.map(function (it) {
    return '<li><span class="bc-name"><a href="' + it.href + '" rel="sponsored nofollow noopener" target="_blank">' + it.name + "</a></span> <span>" + money(it.price) + '</span> <small>checked ' + it.checked + "</small></li>";
  }).join("");
  var alt = tier.alt ? '<p class="small">Alternative basket: ' + tier.alt.items.join(" + ") + " (" + money(tier.alt.total) + ").</p>" : "";
  out.innerHTML = "<h3>" + tier.band + ": " + tier.name + "</h3><p>" + tier.note + '</p><ul class="bc-lines">' + rows + '</ul><p class="bc-total">Dated hardware total: <strong>' + money(tier.total) + "</strong></p>" + alt +
    '<p class="small">Amazon UK snapshots. Excludes delivery, software, a computer or console, and installation.</p>';
}
document.addEventListener("click", function (e) {
  var b = e.target.closest && e.target.closest("[data-bc-tier]");
  if (b) {
    bcState.tier = b.getAttribute("data-bc-tier");
    bcRenderTiers();
  }
});
document.addEventListener("change", function (e) {
  if (!e.target) return;
  if (e.target.name === "bc-hobby") {
    bcState.hobby = e.target.value;
    bcState.tier = null;
    bcRenderTiers();
  }
  if (e.target.name === "rm-golfer") updateBayReco();
});
document.addEventListener("input", function (e) {
  if (!e.target) return;
  var id = e.target.id || "";
  if (id.indexOf("rm-") === 0 || (e.target.name || "").indexOf("rm-") === 0) updateBayReco();
});
document.addEventListener("click", function (e) {
  if (e.target.closest && e.target.closest("[data-room-preset]")) setTimeout(updateBayReco, 0);
});
if (document.getElementById("bay-reco")) updateBayReco();
if (document.getElementById("build-config")) bcRenderTiers();

/* Garage Fit Checker - new tool (28 Dec 2026) */
var gfcPresets = {
  single: { h: 2.40, w: 2.40, d: 4.90 },
  double: { h: 2.70, w: 5.50, d: 5.50 },
  spare:  { h: 2.40, w: 3.00, d: 4.00 },
  garden: { h: 2.50, w: 4.00, d: 5.00 }
};

function gfcUnits() {
  var el = document.querySelector('input[name="gfc-units"]:checked');
  return el ? el.value : "m";
}

function gfcVal(id) {
  return parseFloat((document.getElementById(id) || {}).value) || 0;
}

function gfcChoice(name, fallback) {
  var el = document.querySelector('input[name="' + name + '"]:checked');
  return el ? el.value : fallback;
}

function gfcMetresFromFtIn(ftId, inId) {
  var ft = gfcVal(ftId);
  var inch = gfcVal(inId);
  return (ft + inch / 12) / M_TO_FT;
}

function gfcDimMetres(dim) {
  if (gfcUnits() === "ft") return gfcMetresFromFtIn("gfc-" + dim + "-ft", "gfc-" + dim + "-in");
  return gfcVal("gfc-" + dim);
}

function gfcSyncFromMetres() {
  ["h", "w", "d"].forEach(function (dim) {
    var el = document.getElementById("gfc-" + dim);
    if (!el) return;
    var parts = splitFtIn(gfcVal("gfc-" + dim));
    var ftEl = document.getElementById("gfc-" + dim + "-ft");
    var inEl = document.getElementById("gfc-" + dim + "-in");
    if (ftEl) ftEl.value = parts.ft;
    if (inEl) inEl.value = parts.inch;
  });
}

function gfcSyncFromImperial() {
  ["h", "w", "d"].forEach(function (dim) {
    var el = document.getElementById("gfc-" + dim);
    if (!el) return;
    var m = gfcMetresFromFtIn("gfc-" + dim + "-ft", "gfc-" + dim + "-in");
    el.value = (Math.round(m * 100) / 100).toFixed(2);
  });
}

function gfcApplyPanels() {
  var unit = gfcUnits();
  document.querySelectorAll("[data-gfc-panel]").forEach(function (panel) {
    panel.hidden = panel.getAttribute("data-gfc-panel") !== unit;
  });
}

function gfcFmtEntered(metres) {
  return fmtMeasure(metres, gfcUnits() === "ft" ? "ft" : "m");
}

function updateGarageFit() {
  var box = document.getElementById("gfc-results");
  if (!box) return;
  var garageProblems = gfcUnits() === "ft"
    ? imperialProblems("gfc-", ["h", "w", "d"], ["ceiling height", "room width", "room depth"])
    : metricProblems(["gfc-h", "gfc-w", "gfc-d"], ["Ceiling height in metres", "Room width in metres", "Room depth in metres"]);
  if (showMeasureProblems(box, garageProblems)) return;

  var h = gfcDimMetres("h");
  var w = gfcDimMetres("w");
  var d = gfcDimMetres("d");
  var hand = gfcChoice("gfc-hand", "right");
  var height = gfcChoice("gfc-height", "over");
  var monitor = gfcChoice("gfc-monitor", "either");
  
  var needW = hand === "both" ? 3.96 : 3.66;
  var radarDepth = 4.57;
  var cameraWidth = 0.5;
  
  var cards = [];
  
  // Ceiling verdict
  var ceilCls, ceilText;
  if (h >= 3.05) {
    ceilCls = "fit-ok";
    ceilText = "Meets SkyTrak's 10 ft (3.05 m) figure for typically ample clearance. Confirm with a slow driver swing from the mat.";
  } else if (h >= 2.74) {
    ceilCls = "fit-warn";
    if (height === "under") {
      ceilText = "Meets 9 ft (2.74 m). Rapsodo says this may suit golfers about 5 ft 8 in and under. Do a slow swing test.";
    } else {
      ceilText = "Between 9 ft (2.74 m) and 10 ft (3.05 m). Rapsodo says taller golfers may need 10 or 11 ft. Do a slow swing test.";
    }
  } else {
    ceilCls = "fit-no";
    ceilText = "Under 9 ft (2.74 m). A full driver swing may hit the ceiling, a beam or a garage door track.";
  }
  cards.push('<div class="fit-card ' + ceilCls + '"><strong>Ceiling: ' + gfcFmtEntered(h) + '</strong> ' + ceilText + '</div>');
  
  // Width verdict
  var widthCls, widthText;
  if (w >= needW) {
    widthCls = "fit-ok";
    widthText = "Meets SkyTrak's suggested 12 ft (3.66 m)" + (hand === "both" ? " plus extra for left- and right-handed golfers" : "") + ". Room for enclosure and swing.";
  } else {
    widthCls = "fit-warn";
    widthText = "Under SkyTrak's generally suggested 12 ft (3.66 m) width. That official page no longer states a 10 x 10 ft minimum. Check swing clearance and the listed screen width on their own.";
  }
  cards.push('<div class="fit-card ' + widthCls + '"><strong>Width: ' + gfcFmtEntered(w) + '</strong> ' + widthText + '</div>');
  
  // Launch monitor recommendation
  var monCls, monTitle, monText;
  if (d >= radarDepth && w >= needW) {
    monCls = "fit-ok";
    monTitle = "Either radar or camera suits this room";
    monText = "Depth of " + gfcFmtEntered(d) + " meets Rapsodo's 15 ft+ (4.57 m) indoor total. Both behind-the-ball radar (Garmin R10, Rapsodo) and beside-the-ball camera (SkyTrak, Garmin R50) can work.";
  } else if (d >= 4.2) {
    monCls = "fit-warn";
    monTitle = "Radar only at the shorter official layout";
    monText = "Depth of " + gfcFmtEntered(d) + " meets the Garmin R10 layout of 1.8 m behind the tee plus at least 2.4 m of ball flight, but not Rapsodo's official total of a little more than 15 ft (about 4.57 m). A beside-the-ball camera unit does not need that space behind the golfer.";
  } else {
    monCls = "fit-warn";
    monTitle = "Depth is under the official radar layouts";
    monText = "Depth of " + gfcFmtEntered(d) + " is less than the official radar layouts already cited on this site (Garmin R10 about 4.2 m at its shortest, Rapsodo a little more than 15 ft, about 4.57 m). A beside-the-ball camera unit does not need room behind the golfer. Check each official figure on its own.";
  }
  cards.push('<div class="fit-card ' + monCls + '"><strong>' + monTitle + '</strong> ' + monText + '</div>');
  
  // Screen size suggestion
  var simW = 2.4;
  var goW = 2.9;
  var screenCls = w >= goW ? "fit-ok" : (w >= simW ? "fit-warn" : "fit-no");
  var screenText;
  if (w >= goW) {
    screenText = "Room width " + gfcFmtEntered(w) + " is at least the GoSports listing width of 2.9 m and the SimSpace Deluxe listing width of 2.4 m. You still need side clearance for a swing. Use the screen and throw calculator for official throw distances.";
  } else if (w >= simW) {
    screenText = "Room width " + gfcFmtEntered(w) + " is at least the SimSpace Deluxe listing width of 2.4 m, and under the GoSports listing width of 2.9 m. Confirm the size on the current listing.";
  } else {
    screenText = "Room width " + gfcFmtEntered(w) + " is under the SimSpace Deluxe listing width of 2.4 m. Neither listed impact screen on this site fits wall to wall.";
  }
  cards.push('<div class="fit-card ' + screenCls + '"><strong>Listed impact-screen widths</strong> ' + screenText + '</div>');
  
  box.innerHTML = cards.join("") + '<p class="room-measure-note">These results use official figures from SkyTrak, Rapsodo and Garmin manuals. Always do a slow swing test before installing equipment.</p>';
}

document.addEventListener("click", function (e) {
  var preset = e.target.closest && e.target.closest("[data-gfc-preset]");
  if (preset) {
    var key = preset.getAttribute("data-gfc-preset");
    var vals = gfcPresets[key];
    if (vals) {
      document.getElementById("gfc-h").value = vals.h.toFixed(2);
      document.getElementById("gfc-w").value = vals.w.toFixed(2);
      document.getElementById("gfc-d").value = vals.d.toFixed(2);
      gfcSyncFromMetres();
      updateGarageFit();
    }
  }
});

document.addEventListener("input", function (e) {
  if (!e.target) return;
  var id = e.target.id || "";
  if (id.indexOf("gfc-") === 0) {
    if (/-ft$|-in$/.test(id)) gfcSyncFromImperial();
    else gfcSyncFromMetres();
    updateGarageFit();
  }
});

document.addEventListener("change", function (e) {
  if (!e.target) return;
  if (e.target.name === "gfc-units") {
    if (e.target.value === "ft") gfcSyncFromMetres();
    else gfcSyncFromImperial();
    gfcApplyPanels();
    updateGarageFit();
  }
  if (e.target.name && e.target.name.indexOf("gfc-") === 0) updateGarageFit();
});

if (document.getElementById("garage-fit-checker")) {
  gfcSyncFromMetres();
  gfcApplyPanels();
  updateGarageFit();
}

/* UK Budget Builder - new tool (28 Dec 2026) */
function ukbbData() {
  var el = document.getElementById("ukbb-data");
  try { return el ? JSON.parse(el.textContent) : null; } catch (e) { return null; }
}

function renderUKBudgetBuilder() {
  var data = ukbbData();
  var grid = document.getElementById("ukbb-grid");
  var results = document.getElementById("ukbb-results");
  if (!data || !grid || !results) return;
  
  var cats = data.categories || [];
  var html = [];
  
  cats.forEach(function (cat) {
    html.push('<div class="budget-select-group">');
    html.push('<label for="ukbb-' + cat.id + '">' + escapeHtml(cat.label) + (cat.required ? ' *' : ' (optional)') + '</label>');
    html.push('<select id="ukbb-' + cat.id + '" data-ukbb-cat="' + cat.id + '">');
    if (!cat.required) {
      html.push('<option value="">Skip this category</option>');
    }
    cat.options.forEach(function (opt, idx) {
      var selected = cat.required && idx === 0 ? ' selected' : '';
      html.push('<option value="' + idx + '"' + selected + '>' + escapeHtml(opt.name) + ' (£' + opt.price_low + '–£' + opt.price_high + ')</option>');
    });
    html.push('</select>');
    html.push('</div>');
  });
  
  grid.innerHTML = html.join("");
  updateUKBudgetBuilder();
}

function updateUKBudgetBuilder() {
  var data = ukbbData();
  var results = document.getElementById("ukbb-results");
  if (!data || !results) return;
  
  var cats = data.categories || [];
  var totalLow = 0;
  var totalHigh = 0;
  var items = [];
  
  cats.forEach(function (cat) {
    var sel = document.getElementById("ukbb-" + cat.id);
    if (!sel || sel.value === "") return;
    var idx = parseInt(sel.value, 10);
    var opt = cat.options[idx];
    if (opt) {
      totalLow += opt.price_low;
      totalHigh += opt.price_high;
      items.push({
        name: opt.name,
        low: opt.price_low,
        high: opt.price_high,
        note: opt.note,
        checked: opt.checked
      });
    }
  });
  
  if (items.length === 0) {
    results.innerHTML = '<p><strong>No items selected.</strong> Choose components above to build your budget.</p>';
    return;
  }
  
  var html = [];
  html.push('<h3>Your estimated UK budget</h3>');
  html.push('<div class="fit-card fit-ok"><strong>Total: £' + totalLow.toLocaleString() + ' – £' + totalHigh.toLocaleString() + '</strong></div>');
  
  html.push('<h4>Shopping checklist</h4>');
  html.push('<ul class="budget-checklist">');
  items.forEach(function (item) {
    html.push('<li><strong>' + escapeHtml(item.name) + '</strong>: £' + item.low + '–£' + item.high);
    if (item.note) html.push(' <span class="small">(' + escapeHtml(item.note) + ')</span>');
    if (item.checked && item.checked !== "N/A" && item.checked !== "Est.") html.push(' <span class="small">Checked ' + escapeHtml(item.checked) + '</span>');
    html.push('</li>');
  });
  html.push('</ul>');
  
  html.push('<p class="small">Prices are ranges based on dated Amazon UK snapshots and estimates. Actual prices vary by seller and change over time. Excludes delivery, installation and software subscriptions.</p>');
  
  results.innerHTML = html.join("");
}

document.addEventListener("change", function (e) {
  if (e.target && e.target.hasAttribute && e.target.hasAttribute("data-ukbb-cat")) {
    updateUKBudgetBuilder();
  }
});

if (document.getElementById("uk-budget-builder")) {
  renderUKBudgetBuilder();
}

/* Overnight tools, 28 Dec 2026 */
function stcUnits() {
  var el = document.querySelector('input[name="stc-units"]:checked');
  return el ? el.value : "m";
}
function stcMetresFromFtIn(ftId, inId) {
  return (gfcVal(ftId) + gfcVal(inId) / 12) / M_TO_FT;
}
function stcDim(dim) {
  if (stcUnits() === "ft") return stcMetresFromFtIn("stc-" + dim + "-ft", "stc-" + dim + "-in");
  return gfcVal("stc-" + dim);
}
function stcSyncFromMetres() {
  ["w", "h", "d"].forEach(function (dim) {
    var el = document.getElementById("stc-" + dim);
    if (!el) return;
    var parts = splitFtIn(gfcVal("stc-" + dim));
    var ftEl = document.getElementById("stc-" + dim + "-ft");
    var inEl = document.getElementById("stc-" + dim + "-in");
    if (ftEl) ftEl.value = parts.ft;
    if (inEl) inEl.value = parts.inch;
  });
}
function stcSyncFromImperial() {
  ["w", "h", "d"].forEach(function (dim) {
    var el = document.getElementById("stc-" + dim);
    if (!el) return;
    el.value = (Math.round(stcMetresFromFtIn("stc-" + dim + "-ft", "stc-" + dim + "-in") * 100) / 100).toFixed(2);
  });
}
function stcApplyPanels() {
  var unit = stcUnits();
  document.querySelectorAll("[data-stc-panel]").forEach(function (panel) {
    panel.hidden = panel.getAttribute("data-stc-panel") !== unit;
  });
}
function updateScreenThrow() {
  var box = document.getElementById("stc-results");
  if (!box) return;
  var stcProblems = stcUnits() === "ft"
    ? imperialProblems("stc-", ["w", "h", "d"], ["room width", "ceiling height", "depth from the screen wall"])
    : metricProblems(["stc-w", "stc-h", "stc-d"], ["Room width in metres", "Ceiling height in metres", "Depth from the screen wall in metres"]);
  if (showMeasureProblems(box, stcProblems)) return;
  var w = stcDim("w");
  var h = stcDim("h");
  var d = stcDim("d");
  var screen = gfcChoice("stc-screen", "simspace");
  var listed = screen === "gosports"
    ? { name: "GoSports listing facts", width: 2.9, height: 2.29, simspace: false }
    : { name: "SimSpace Deluxe listing", width: 2.4, height: 2.5, simspace: true };
  var cards = [];
  var widthNeed = listed.width;
  var widthCls = w >= widthNeed ? "fit-ok" : "fit-no";
  var widthText = w >= widthNeed
    ? "Room width " + fmtMeasure(w, stcUnits() === "ft" ? "ft" : "m") + " is at least the listed screen width of " + listed.width.toFixed(2) + " m. You still need side clearance for a swing and any side netting."
    : "Room width " + fmtMeasure(w, stcUnits() === "ft" ? "ft" : "m") + " is under the listed screen width of " + listed.width.toFixed(2) + " m. This listed screen does not fit wall to wall.";
  cards.push('<div class="fit-card ' + widthCls + '"><strong>Width against ' + listed.name + '</strong> ' + widthText + "</div>");
  var heightCls = h >= listed.height ? "fit-warn" : "fit-no";
  var heightText = h >= listed.height
    ? "Ceiling from the mat is " + fmtMeasure(h, stcUnits() === "ft" ? "ft" : "m") + ". The listed screen height is " + listed.height.toFixed(2) + " m. That comparison is height only. You still need a slow swing test against official ceiling figures."
    : "Ceiling from the mat is " + fmtMeasure(h, stcUnits() === "ft" ? "ft" : "m") + ", under the listed screen height of " + listed.height.toFixed(2) + " m. This listed screen is taller than the measured ceiling.";
  cards.push('<div class="fit-card ' + heightCls + '"><strong>Listed screen height</strong> ' + heightText + "</div>");
  if (listed.simspace) {
    var gapMin = 12 * 0.0254;
    var gapMax = 16 * 0.0254;
    cards.push('<div class="fit-card fit-warn"><strong>Official SimSpace wall gap</strong> Official SimSpace care guidance is 12 to 16 inches (' + gapMin.toFixed(2) + " to " + gapMax.toFixed(2) + " m) from any wall. That gap uses depth behind the fabric, not the throw distance.</div>");
  } else {
    cards.push('<div class="fit-card fit-warn"><strong>Wall gap</strong> Follow the maker of the screen you buy. The official 12 to 16 inch figure already cited on this site is for SimSpace screens.</div>');
  }
  var throws = [
    { name: "BenQ TH671ST or AH700ST, official 0.69", ratio: 0.69 },
    { name: "BenQ TH671ST or AH700ST, official 0.83", ratio: 0.83 },
    { name: "Optoma GT1080HDR, official 0.49:1", ratio: 0.49 }
  ];
  throws.forEach(function (row) {
    var dist = listed.width * row.ratio;
    var cls = d >= dist ? "fit-ok" : "fit-no";
    var text = "Throw distance is listed width " + listed.width.toFixed(2) + " m times " + row.ratio + " = " + fmtMeasure(dist, stcUnits() === "ft" ? "ft" : "m") + ". Measured depth from the screen wall is " + fmtMeasure(d, stcUnits() === "ft" ? "ft" : "m") + ". Throw is lens to image only.";
    cards.push('<div class="fit-card ' + cls + '"><strong>' + row.name + "</strong> " + text + "</div>");
  });
  box.innerHTML = cards.join("") + '<p class="room-measure-note">Listed sizes and official throw ratios only. Confirm the current listing and the maker\'s mount notes before you drill.</p>';
}
document.addEventListener("input", function (e) {
  if (!e.target) return;
  var id = e.target.id || "";
  if (id.indexOf("stc-") === 0) {
    if (/-ft$|-in$/.test(id)) stcSyncFromImperial();
    else stcSyncFromMetres();
    updateScreenThrow();
  }
  if (id.indexOf("rfc-") === 0) {
    if (/-ft$|-in$/.test(id)) rfcSyncFromImperial();
    else rfcSyncFromMetres();
    updateRaceFit();
  }
});
document.addEventListener("change", function (e) {
  if (!e.target) return;
  if (e.target.name === "stc-units") {
    if (e.target.value === "ft") stcSyncFromMetres();
    else stcSyncFromImperial();
    stcApplyPanels();
    updateScreenThrow();
  }
  if (e.target.name === "stc-screen") updateScreenThrow();
  if (e.target.name === "rfc-units") {
    if (e.target.value === "ft") rfcSyncFromMetres();
    else rfcSyncFromImperial();
    rfcApplyPanels();
    updateRaceFit();
  }
  if (e.target.hasAttribute && e.target.hasAttribute("data-ycp-cat")) updateYearCost();
  if (e.target.hasAttribute && e.target.hasAttribute("data-bsc")) updateBeginnerChecklist();
  if (e.target.hasAttribute && e.target.hasAttribute("data-fbc")) updateFlightChecklist();
  if (e.target.hasAttribute && e.target.hasAttribute("data-rbc")) updateRacingChecklist();
});
if (document.getElementById("screen-throw-calc")) {
  stcSyncFromMetres();
  stcApplyPanels();
  updateScreenThrow();
}

function ycpData() {
  var el = document.getElementById("ycp-data");
  try { return el ? JSON.parse(el.textContent || "[]") : []; } catch (err) { return []; }
}
function renderYearCost() {
  var grid = document.getElementById("ycp-grid");
  var items = ycpData();
  if (!grid || !items.length) return;
  var cats = [
    ["launch-monitor", "Launch monitor"],
    ["net", "Net or cage"],
    ["enclosure", "Enclosure"],
    ["screen", "Impact screen"],
    ["mat", "Hitting mat"],
    ["projector", "Projector"],
    ["software", "Official software or credits"]
  ];
  var html = [];
  cats.forEach(function (pair) {
    var rows = items.filter(function (it) { return it.cat === pair[0]; });
    if (!rows.length) return;
    html.push('<div class="budget-select-group"><label for="ycp-' + pair[0] + '">' + pair[1] + "</label>");
    html.push('<select id="ycp-' + pair[0] + '" data-ycp-cat="' + pair[0] + '">');
    html.push('<option value="">Skip this row</option>');
    rows.forEach(function (it, idx) {
      html.push('<option value="' + idx + '">' + escapeHtml(it.name) + " (" + moneyIn(it.price, it.currency) + ")</option>");
    });
    html.push("</select></div>");
    grid.setAttribute("data-ycp-ready", "1");
  });
  grid.innerHTML = html.join("");
  grid._ycpItems = items;
  updateYearCost();
}
function updateYearCost() {
  var grid = document.getElementById("ycp-grid");
  var box = document.getElementById("ycp-results");
  if (!grid || !box) return;
  var items = grid._ycpItems || ycpData();
  var gbp = 0;
  var usd = 0;
  var lines = [];
  grid.querySelectorAll("[data-ycp-cat]").forEach(function (sel) {
    if (sel.value === "") return;
    var cat = sel.getAttribute("data-ycp-cat");
    var rows = items.filter(function (it) { return it.cat === cat; });
    var it = rows[parseInt(sel.value, 10)];
    if (!it) return;
    if (it.currency === "USD") usd += Number(it.price) || 0;
    else gbp += Number(it.price) || 0;
    lines.push("<li><strong>" + escapeHtml(it.name) + "</strong> " + moneyIn(it.price, it.currency) + ' <span class="small">(' + escapeHtml(it.checked) + "; " + escapeHtml(it.source) + ")</span></li>");
  });
  if (!lines.length) {
    box.innerHTML = "<p>Skip or pick a row. Hardware stays in pounds. Official GSPro and SkyTrak figures stay in US dollars.</p>";
    return;
  }
  var html = "<h3>Dated first-year lines</h3><ul class=\"budget-checklist\">" + lines.join("") + "</ul>";
  html += '<div class="fit-card fit-ok"><strong>Hardware and sterling software: ' + moneyIn(gbp, "GBP") + "</strong> Amazon UK snapshots and official sterling software only.</div>";
  if (usd) {
    html += '<div class="fit-card fit-warn"><strong>Official software in US dollars: ' + moneyIn(usd, "USD") + "</strong> Quoted as published. Not converted to sterling, and not added to the pound total.</div>";
  }
  html += '<p class="small">Excluded: delivery, a computer or tablet, electrical work, electricity, Garmin Golf membership (no sterling price read on 30 Nov 2026), and any fee we have not dated.</p>';
  box.innerHTML = html;
}
if (document.getElementById("year-cost-planner")) renderYearCost();

function beginnerKey() { return "hsp-beginner-checklist"; }
function updateBeginnerChecklist() {
  var root = document.getElementById("beginner-setup-checklist");
  if (!root) return;
  var boxes = root.querySelectorAll("[data-bsc]");
  var state = {};
  var n = 0;
  boxes.forEach(function (box) {
    state[box.getAttribute("data-bsc")] = !!box.checked;
    if (box.checked) n += 1;
  });
  try { localStorage.setItem(beginnerKey(), JSON.stringify(state)); } catch (err) {}
  var prog = document.getElementById("bsc-progress");
  if (prog) prog.textContent = n + " of " + boxes.length + " steps ticked on this device.";
}
function loadBeginnerChecklist() {
  var root = document.getElementById("beginner-setup-checklist");
  if (!root) return;
  var state = {};
  try { state = JSON.parse(localStorage.getItem(beginnerKey()) || "{}"); } catch (err) { state = {}; }
  root.querySelectorAll("[data-bsc]").forEach(function (box) {
    box.checked = !!state[box.getAttribute("data-bsc")];
  });
  updateBeginnerChecklist();
}
document.addEventListener("click", function (e) {
  if (e.target && e.target.id === "print-beginner-checklist") window.print();
  if (e.target && e.target.id === "reset-beginner-checklist") {
    try { localStorage.removeItem(beginnerKey()); } catch (err) {}
    document.querySelectorAll("[data-bsc]").forEach(function (box) { box.checked = false; });
    updateBeginnerChecklist();
  }
});
if (document.getElementById("beginner-setup-checklist")) loadBeginnerChecklist();

function flightChecklistKey() { return "hsp-flight-beginner-checklist"; }
function updateFlightChecklist() {
  var root = document.getElementById("flight-beginner-checklist");
  if (!root) return;
  var boxes = root.querySelectorAll("[data-fbc]");
  var state = {};
  var n = 0;
  boxes.forEach(function (box) {
    state[box.getAttribute("data-fbc")] = !!box.checked;
    if (box.checked) n += 1;
  });
  try { localStorage.setItem(flightChecklistKey(), JSON.stringify(state)); } catch (err) {}
  var prog = document.getElementById("fbc-progress");
  if (prog) prog.textContent = n + " of " + boxes.length + " steps ticked on this device.";
}
function loadFlightChecklist() {
  var root = document.getElementById("flight-beginner-checklist");
  if (!root) return;
  var state = {};
  try { state = JSON.parse(localStorage.getItem(flightChecklistKey()) || "{}"); } catch (err) { state = {}; }
  root.querySelectorAll("[data-fbc]").forEach(function (box) {
    box.checked = !!state[box.getAttribute("data-fbc")];
  });
  updateFlightChecklist();
}
document.addEventListener("click", function (e) {
  if (e.target && e.target.id === "print-flight-checklist") window.print();
  if (e.target && e.target.id === "reset-flight-checklist") {
    try { localStorage.removeItem(flightChecklistKey()); } catch (err) {}
    document.querySelectorAll("[data-fbc]").forEach(function (box) { box.checked = false; });
    updateFlightChecklist();
  }
});
if (document.getElementById("flight-beginner-checklist")) loadFlightChecklist();

function racingChecklistKey() { return "hsp-racing-beginner-checklist"; }
function updateRacingChecklist() {
  var root = document.getElementById("racing-beginner-checklist");
  if (!root) return;
  var boxes = root.querySelectorAll("[data-rbc]");
  var state = {};
  var n = 0;
  boxes.forEach(function (box) {
    state[box.getAttribute("data-rbc")] = !!box.checked;
    if (box.checked) n += 1;
  });
  try { localStorage.setItem(racingChecklistKey(), JSON.stringify(state)); } catch (err) {}
  var prog = document.getElementById("rbc-progress");
  if (prog) prog.textContent = n + " of " + boxes.length + " steps ticked on this device.";
}
function loadRacingChecklist() {
  var root = document.getElementById("racing-beginner-checklist");
  if (!root) return;
  var state = {};
  try { state = JSON.parse(localStorage.getItem(racingChecklistKey()) || "{}"); } catch (err) { state = {}; }
  root.querySelectorAll("[data-rbc]").forEach(function (box) {
    box.checked = !!state[box.getAttribute("data-rbc")];
  });
  updateRacingChecklist();
}
document.addEventListener("click", function (e) {
  if (e.target && e.target.id === "print-racing-checklist") window.print();
  if (e.target && e.target.id === "reset-racing-checklist") {
    try { localStorage.removeItem(racingChecklistKey()); } catch (err) {}
    document.querySelectorAll("[data-rbc]").forEach(function (box) { box.checked = false; });
    updateRacingChecklist();
  }
});
if (document.getElementById("racing-beginner-checklist")) loadRacingChecklist();

function rfcUnits() {
  var el = document.querySelector('input[name="rfc-units"]:checked');
  return el ? el.value : "m";
}
function rfcMetresFromFtIn(ftId, inId) {
  return (gfcVal(ftId) + gfcVal(inId) / 12) / M_TO_FT;
}
function rfcDim(dim) {
  if (rfcUnits() === "ft") return rfcMetresFromFtIn("rfc-" + dim + "-ft", "rfc-" + dim + "-in");
  return gfcVal("rfc-" + dim);
}
function rfcSyncFromMetres() {
  ["l", "w"].forEach(function (dim) {
    var el = document.getElementById("rfc-" + dim);
    if (!el) return;
    var parts = splitFtIn(gfcVal("rfc-" + dim));
    var ftEl = document.getElementById("rfc-" + dim + "-ft");
    var inEl = document.getElementById("rfc-" + dim + "-in");
    if (ftEl) ftEl.value = parts.ft;
    if (inEl) inEl.value = parts.inch;
  });
}
function rfcSyncFromImperial() {
  ["l", "w"].forEach(function (dim) {
    var el = document.getElementById("rfc-" + dim);
    if (!el) return;
    el.value = (Math.round(rfcMetresFromFtIn("rfc-" + dim + "-ft", "rfc-" + dim + "-in") * 100) / 100).toFixed(2);
  });
}
function rfcApplyPanels() {
  var unit = rfcUnits();
  document.querySelectorAll("[data-rfc-panel]").forEach(function (panel) {
    panel.hidden = panel.getAttribute("data-rfc-panel") !== unit;
  });
}
function updateRaceFit() {
  var box = document.getElementById("rfc-results");
  if (!box) return;
  var raceProblems = (typeof rfcUnits === "function" && rfcUnits() === "ft")
    ? imperialProblems("rfc-", ["l", "w"], ["clear length", "clear width"])
    : metricProblems(["rfc-l", "rfc-w"], ["Clear length in metres", "Clear width in metres"]);
  if (showMeasureProblems(box, raceProblems)) return;
  var len = rfcDim("l");
  var wid = rfcDim("w");
  var rigs = [
    { name: "Grefinity wheel stand, listed 57.4 x 48 cm", l: 0.574, w: 0.48 },
    { name: "Playseat Challenge ActiFit, official 136 x 54 cm", l: 1.36, w: 0.54 },
    { name: "Next Level Racing F-GT, official GT 140 x 60 cm", l: 1.40, w: 0.60 },
    { name: "Next Level Racing F-GT, official Formula 170 x 60 cm", l: 1.70, w: 0.60 }
  ];
  var cards = rigs.map(function (rig) {
    var fits = len >= rig.l && wid >= rig.w;
    var cls = fits ? "fit-ok" : "fit-no";
    var text = fits
      ? "Your clear floor covers this footprint. Add space to get in and out, and depth for a screen. Those extras are not in the official figure."
      : "Your clear floor is under this footprint. Measure again, or compare a smaller format on the room size guide.";
    return '<div class="fit-card ' + cls + '"><strong>' + rig.name + "</strong> " + text + "</div>";
  });
  box.innerHTML = cards.join("") + '<p class="room-measure-note">Official or listed footprints only. No invented doorway width or ceiling height.</p>';
}
if (document.getElementById("race-fit-checker")) {
  rfcSyncFromMetres();
  rfcApplyPanels();
  updateRaceFit();
}

function vdpUnits() {
  var el = document.querySelector('input[name="vdp-units"]:checked');
  return el ? el.value : "m";
}
function vdpMetresFromFtIn(ftId, inId) {
  return (gfcVal(ftId) + gfcVal(inId) / 12) / M_TO_FT;
}
function vdpDim(dim) {
  if (vdpUnits() === "ft") return vdpMetresFromFtIn("vdp-" + dim + "-ft", "vdp-" + dim + "-in");
  return gfcVal("vdp-" + dim);
}
function vdpSyncFromMetres() {
  ["d", "s"].forEach(function (dim) {
    var parts = splitFtIn(gfcVal("vdp-" + dim));
    var ftEl = document.getElementById("vdp-" + dim + "-ft");
    var inEl = document.getElementById("vdp-" + dim + "-in");
    if (ftEl) ftEl.value = parts.ft;
    if (inEl) inEl.value = parts.inch;
  });
}
function vdpSyncFromImperial() {
  ["d", "s"].forEach(function (dim) {
    var el = document.getElementById("vdp-" + dim);
    if (!el) return;
    el.value = (Math.round(vdpMetresFromFtIn("vdp-" + dim + "-ft", "vdp-" + dim + "-in") * 100) / 100).toFixed(2);
  });
}
function vdpApplyPanels() {
  var unit = vdpUnits();
  document.querySelectorAll("[data-vdp-panel]").forEach(function (panel) {
    panel.hidden = panel.getAttribute("data-vdp-panel") !== unit;
  });
}
function updateViewingDistance() {
  var box = document.getElementById("vdp-results");
  if (!box) return;
  var vdpProblems = vdpUnits() === "ft"
    ? imperialProblems("vdp-", ["d", "s"], ["clear depth", "planned standing distance"])
    : metricProblems(["vdp-d", "vdp-s"], ["Clear depth in metres", "Planned standing distance in metres"]);
  if (showMeasureProblems(box, vdpProblems)) return;
  var depth = vdpDim("d");
  var stand = vdpDim("s");
  var catcher = gfcChoice("vdp-catch", "simspace");
  var unit = vdpUnits() === "ft" ? "ft" : "m";
  var cards = [];
  var simMin = 10 / M_TO_FT;
  var simMax = 12 / M_TO_FT;
  var eightFt = 8 / M_TO_FT;
  if (stand > depth) {
    cards.push('<div class="fit-card fit-no"><strong>Standing distance against clear depth</strong> Planned standing distance ' + fmtMeasure(stand, unit) + " is deeper than the clear depth " + fmtMeasure(depth, unit) + ". The hitting position would sit behind the usable floor.</div>");
  } else {
    cards.push('<div class="fit-card fit-ok"><strong>Standing distance against clear depth</strong> Planned standing distance ' + fmtMeasure(stand, unit) + " sits inside the clear depth " + fmtMeasure(depth, unit) + ".</div>");
  }
  if (catcher === "simspace") {
    var simCls = stand + 1e-9 >= simMin ? "fit-ok" : "fit-no";
    var simText = stand + 1e-9 >= simMin
      ? "Official SimSpace care guidance is to stand at least 10 to 12 feet (" + fmtMeasure(simMin, "ft") + " to " + fmtMeasure(simMax, "ft") + ") from the screen. Your planned distance meets the 10 ft minimum."
      : "Official SimSpace care guidance is to stand at least 10 to 12 feet from the screen. Your planned distance is under that official 10 ft minimum.";
    if (stand + 1e-9 >= simMin && stand < simMax) {
      simCls = "fit-warn";
      simText = "Official SimSpace care guidance is to stand at least 10 to 12 feet from the screen. Your planned distance meets 10 ft and is still under 12 ft. The official wording is at least 10 to 12 feet.";
    }
    cards.push('<div class="fit-card ' + simCls + '"><strong>Official SimSpace standing distance</strong> ' + simText + "</div>");
  } else if (catcher === "other-screen") {
    cards.push('<div class="fit-card fit-warn"><strong>Screen maker figure</strong> Follow the maker of the screen you buy. The official 10 to 12 feet figure already cited on this site is for SimSpace screens.</div>');
  } else {
    cards.push('<div class="fit-card fit-warn"><strong>Practice net</strong> A net is a different path. Official Rapsodo wording already cited on this site asks for at least 8 ft from the ball to the net.</div>');
  }
  var garminCls = stand + 1e-9 >= 2.4 ? "fit-ok" : "fit-no";
  cards.push('<div class="fit-card ' + garminCls + '"><strong>Garmin Approach R10 ball flight</strong> Official wording already cited on this site asks for at least 2.4 m (8 ft) of ball flight indoors. Planned standing distance is ' + fmtMeasure(stand, unit) + ".</div>");
  var rapCls = stand + 1e-9 >= eightFt ? "fit-ok" : "fit-no";
  cards.push('<div class="fit-card ' + rapCls + '"><strong>Rapsodo ball to net</strong> Official FAQ wording already cited on this site asks for at least 8 ft from the ball to the net. Radar units also need official depth behind the ball.</div>');
  var sky = 17 / M_TO_FT;
  var skyCls = depth + 1e-9 >= sky ? "fit-ok" : "fit-warn";
  cards.push('<div class="fit-card ' + skyCls + '"><strong>SkyTrak comfortable room depth</strong> Official SkyTrak wording already cited on this site is 17 ft of comfortable room depth. Clear depth entered is ' + fmtMeasure(depth, unit) + ". That is a maker comfort figure, not a UK room standard.</div>");
  var leftover = depth - stand;
  if (leftover > 0.05) {
    cards.push('<div class="fit-card fit-ok"><strong>Depth left behind the hitting position</strong> About ' + fmtMeasure(leftover, unit) + " remains behind the planned standing distance. A spectator should sit behind the swing and out of the ball line. This planner does not invent a chair size or a cinema viewing angle.</div>");
  } else {
    cards.push('<div class="fit-card fit-warn"><strong>Depth left behind the hitting position</strong> Little or no depth remains behind the planned standing distance. There is no spare floor for a spectator in that layout.</div>');
  }
  box.innerHTML = cards.join("") + '<p class="room-measure-note">Official standing and ball-flight figures only. Projector throw stays on the screen and throw calculator.</p>';
}
function rdpChoice(name, fallback) {
  return gfcChoice(name, fallback);
}
function updateRoomDarkness() {
  var box = document.getElementById("rdp-results");
  if (!box) return;
  var glass = rdpChoice("rdp-glass", "none");
  var door = rdpChoice("rdp-door", "na");
  var lm = rdpChoice("rdp-lm", "square");
  var pic = rdpChoice("rdp-pic", "projector");
  var cards = [];
  if (glass === "none" && door !== "open") {
    cards.push('<div class="fit-card fit-ok"><strong>Windows and doors</strong> No window facing the hitting area, and the garage door stays shut or does not apply. Still check the room at the time you will practise.</div>');
  }
  if (glass === "window") {
    cards.push('<div class="fit-card fit-warn"><strong>Window light</strong> A window can light the ball or the screen. Keep bright patches off the catch face, and follow the official lighting note for the launch monitor you own.</div>');
  }
  if (glass === "glass") {
    cards.push('<div class="fit-card fit-warn"><strong>Glass room</strong> A conservatory is a glass room. Official sunlight notes for that setting are collected on the conservatory page. We do not invent a lux figure.</div>');
  }
  if (door === "open") {
    cards.push('<div class="fit-card fit-warn"><strong>Open garage door</strong> An open door can put daylight on the ball and the screen. Close it while you practise if the official lighting note for your unit asks for controlled light.</div>');
  }
  if (lm === "square") {
    var sqCls = glass === "none" && door !== "open" ? "fit-ok" : "fit-no";
    cards.push('<div class="fit-card ' + sqCls + '"><strong>Square Golf Home</strong> Official UK Home wording, re-read 28 Dec 2026, is indoor use only, keep out of direct sunlight, a room with little or no sunlight, and the front of the monitor should not directly face sunlight. Official help wording says bright sunlight or infrared from windows can interfere with readings.</div>');
  } else if (lm === "camera") {
    cards.push('<div class="fit-card fit-warn"><strong>Other camera unit</strong> Read the official manual for the model you own. Official Square Golf Home sunlight wording must not be copied onto Square Golf Omni or onto SkyTrak ST MAX.</div>');
  } else if (lm === "radar") {
    cards.push('<div class="fit-card fit-warn"><strong>Radar unit</strong> Official SkyTrak Launch Monitor wording already cited on the conservatory page says direct sun into the optic lens can create problems for consistent shot capture. That Launch Monitor wording is not treated here as an official ST MAX specification.</div>');
  } else {
    cards.push('<div class="fit-card fit-warn"><strong>Launch monitor not chosen</strong> Camera and radar units publish different official lighting notes. Choose the type after you measure the room.</div>');
  }
  if (pic === "projector") {
    cards.push('<div class="fit-card fit-warn"><strong>Cited projector brightness</strong> Figures already cited on this site are 3,000 ANSI lumens for the TH671ST, 4,000 ANSI lumens for the AH700ST, and 3,800 lumens for the GT1080HDR. Dim lights that fall on the screen face, but keep the mat and your feet visible. We have not measured contrast.</div>');
  } else {
    cards.push('<div class="fit-card fit-ok"><strong>No projector</strong> A net or numbers-only set-up does not need a projected picture. Camera lighting notes still apply if you use a camera unit.</div>');
  }
  box.innerHTML = cards.join("") + '<p class="room-measure-note">Official sunlight notes and cited lumen figures only. No invented lux or blackout rating.</p>';
}
function updateSeatingPlanner() {
  var box = document.getElementById("spp-results");
  if (!box) return;
  var mount = gfcChoice("spp-mount", "stand");
  var loc = gfcChoice("spp-pedal-loc", "floor");
  var pedal = gfcChoice("spp-pedal", "logitech");
  var mounts = {
    stand: "Grefinity wheel stand, listed 57.4 x 48 cm. You still need your own chair.",
    playseat: "Playseat Challenge ActiFit, official 136 x 54 cm unfolded, 9 kg.",
    "fgt-gt": "Next Level Racing F-GT, official GT layout 140 x 60 x 125 cm, 130 kg maximum.",
    "fgt-f": "Next Level Racing F-GT, official Formula layout 170 x 60 x 100 cm, 130 kg maximum.",
    desk: "Desk clamp: no extra cockpit footprint. Pedal reach and wheel height are harder to lock in."
  };
  var cards = [];
  cards.push('<div class="fit-card fit-ok"><strong>Mount footprint</strong> ' + mounts[mount] + " Add space to get in and out. Check the floor with the racing room fit checker.</div>");
  if (loc === "floor") {
    cards.push('<div class="fit-card fit-warn"><strong>Floor pedals</strong> Official Logitech G PRO wording already cited on this site is that 30 kg is likely the maximum unless the pedals are secured, and that lower values may be needed to stop them sliding.</div>');
  } else {
    cards.push('<div class="fit-card fit-ok"><strong>Cockpit or stand plate</strong> Pedals on a plate still need a position you can hold. Official kilogram figures remain maker input ranges, not a target for your legs.</div>');
  }
  if (pedal === "logitech") {
    cards.push('<div class="fit-card fit-warn"><strong>Logitech G PRO Racing Pedals</strong> Already cited figures: up to 100 kg; G HUB default 30 kg; official floor-mount note that 30 kg is likely the maximum unless secured.</div>');
  } else if (pedal === "fanatec") {
    cards.push('<div class="fit-card fit-warn"><strong>Fanatec CSL Elite Pedals V2</strong> Official wording already cited on this site is up to 90 kg measured foot force at the plate; the sensor is rated above 200 kg. That is a maker input range, not a target for your legs.</div>');
  } else if (pedal === "bundled") {
    cards.push('<div class="fit-card fit-warn"><strong>Bundled pedals</strong> Use the official force figure for the set that came with the wheel. This site has not recorded a force figure for every bundled set.</div>');
  } else {
    cards.push('<div class="fit-card fit-warn"><strong>Pedal set not chosen</strong> Read the official force figure for the set you buy. Do not treat a maker maximum as a target.</div>');
  }
  cards.push('<div class="fit-card fit-ok"><strong>Planning order</strong> Pedals first, then wheel, then screen. Sit so you can press each pedal fully with a slight bend left in the knee. Stop if anything hurts. This is not medical advice, and we do not invent a seating angle.</div>');
  box.innerHTML = cards.join("") + '<p class="room-measure-note">Official footprints and official pedal-force notes only.</p>';
}
function seatingKey() { return "hsp-seating-planner"; }
function updateSeatingTicks() {
  var root = document.getElementById("seating-pedal-planner");
  if (!root) return;
  var boxes = root.querySelectorAll("[data-spp]");
  var state = {};
  var n = 0;
  boxes.forEach(function (box) {
    state[box.getAttribute("data-spp")] = !!box.checked;
    if (box.checked) n += 1;
  });
  try { localStorage.setItem(seatingKey(), JSON.stringify(state)); } catch (err) {}
  var prog = document.getElementById("spp-progress");
  if (prog) prog.textContent = n + " of " + boxes.length + " steps ticked on this device.";
}
function loadSeatingTicks() {
  var root = document.getElementById("seating-pedal-planner");
  if (!root) return;
  var state = {};
  try { state = JSON.parse(localStorage.getItem(seatingKey()) || "{}"); } catch (err) { state = {}; }
  root.querySelectorAll("[data-spp]").forEach(function (box) {
    box.checked = !!state[box.getAttribute("data-spp")];
  });
  updateSeatingTicks();
}
function updateAcoustics() {
  var box = document.getElementById("acp-results");
  if (!box) return;
  var proj = gfcChoice("acp-proj", "th671st");
  var cards = [];
  if (proj === "th671st") {
    cards.push('<div class="fit-card fit-ok"><strong>BenQ TH671ST</strong> Official specifications, read 28 Dec 2026, list Acoustic Noise (Typ./Eco.) of 33/29 dB. That is a maker fan rating, not a measurement of a club, a mat or a ball.</div>');
  } else if (proj === "ah700st") {
    cards.push('<div class="fit-card fit-ok"><strong>BenQ AH700ST</strong> Official specifications, read 28 Dec 2026, list Acoustic Noise (Typ./Eco.) of 32/29 dB. That is a maker fan rating, not a measurement of impact noise.</div>');
  } else if (proj === "optoma") {
    cards.push('<div class="fit-card fit-ok"><strong>Optoma GT1080HDR</strong> Official specifications, read 28 Dec 2026, list Noise level (min) 26 dB and (max) 28 dB. That is a maker fan rating, not a measurement of impact noise.</div>');
  } else {
    cards.push('<div class="fit-card fit-warn"><strong>No projector yet</strong> A net or numbers-only set-up has no projector fan. Club, mat and ball sounds still have no measured figure on this site.</div>');
  }
  cards.push('<div class="fit-card fit-warn"><strong>Impact noise</strong> We have not measured a club, a mat or a ball into a net or screen, and we will not invent a decibel figure. Neighbour courtesy stays on the noise and neighbours page.</div>');
  box.innerHTML = cards.join("") + '<p class="room-measure-note">Official projector fan ratings only. No invented impact, treatment or legal figure.</p>';
}
document.addEventListener("input", function (e) {
  if (!e.target) return;
  var id = e.target.id || "";
  if (id.indexOf("vdp-") === 0) {
    if (/-ft$|-in$/.test(id)) vdpSyncFromImperial();
    else vdpSyncFromMetres();
    updateViewingDistance();
  }
});
document.addEventListener("change", function (e) {
  if (!e.target) return;
  if (e.target.name === "vdp-units") {
    if (e.target.value === "ft") vdpSyncFromMetres();
    else vdpSyncFromImperial();
    vdpApplyPanels();
    updateViewingDistance();
  }
  if (e.target.name === "vdp-catch") updateViewingDistance();
  if (e.target.name && e.target.name.indexOf("rdp-") === 0) updateRoomDarkness();
  if (e.target.name && e.target.name.indexOf("spp-") === 0) updateSeatingPlanner();
  if (e.target.hasAttribute && e.target.hasAttribute("data-spp")) updateSeatingTicks();
  if (e.target.name === "acp-proj") updateAcoustics();
});
document.addEventListener("click", function (e) {
  if (e.target && e.target.id === "print-seating-planner") window.print();
  if (e.target && e.target.id === "reset-seating-planner") {
    try { localStorage.removeItem(seatingKey()); } catch (err) {}
    document.querySelectorAll("[data-spp]").forEach(function (box) { box.checked = false; });
    updateSeatingTicks();
  }
});
if (document.getElementById("viewing-distance-planner")) {
  vdpSyncFromMetres();
  vdpApplyPanels();
  updateViewingDistance();
}
if (document.getElementById("room-darkness-planner")) updateRoomDarkness();
if (document.getElementById("seating-pedal-planner")) {
  updateSeatingPlanner();
  loadSeatingTicks();
}
if (document.getElementById("acoustics-planner")) updateAcoustics();

function ffcUnits() {
  var el = document.querySelector('input[name="ffc-units"]:checked');
  return el ? el.value : "m";
}
function ffcLayout() {
  var el = document.querySelector('input[name="ffc-layout"]:checked');
  return el ? el.value : "desk";
}
function ffcMetresFromFtIn(ftId, inId) {
  return (gfcVal(ftId) + gfcVal(inId) / 12) / M_TO_FT;
}
function ffcDim(dim) {
  if (ffcUnits() === "ft" && document.getElementById("ffc-" + dim + "-ft")) {
    return ffcMetresFromFtIn("ffc-" + dim + "-ft", "ffc-" + dim + "-in");
  }
  return gfcVal("ffc-" + dim);
}
function ffcSyncFromMetres() {
  ["dw", "dd", "cl", "cw"].forEach(function (dim) {
    var el = document.getElementById("ffc-" + dim);
    if (!el) return;
    var parts = splitFtIn(gfcVal("ffc-" + dim));
    var ftEl = document.getElementById("ffc-" + dim + "-ft");
    var inEl = document.getElementById("ffc-" + dim + "-in");
    if (ftEl) ftEl.value = parts.ft;
    if (inEl) inEl.value = parts.inch;
  });
}
var ffcImperialDirty = {};
function ffcSyncFromImperial() {
  ["dw", "dd", "cl", "cw"].forEach(function (dim) {
    if (!ffcImperialDirty[dim]) return;
    var el = document.getElementById("ffc-" + dim);
    if (!el) return;
    el.value = (Math.round(ffcMetresFromFtIn("ffc-" + dim + "-ft", "ffc-" + dim + "-in") * 100) / 100).toFixed(2);
    ffcImperialDirty[dim] = false;
  });
}
function ffcApplyPanels() {
  var unit = ffcUnits();
  var layout = ffcLayout();
  document.querySelectorAll("[data-ffc-panel]").forEach(function (panel) {
    panel.hidden = panel.getAttribute("data-ffc-panel") !== unit;
  });
  document.querySelectorAll("[data-ffc-layout]").forEach(function (panel) {
    panel.hidden = panel.getAttribute("data-ffc-layout") !== layout;
  });
  var pedals = document.getElementById("ffc-pedals");
  var pedalBox = document.querySelector("[data-ffc-pedals]");
  if (pedalBox) pedalBox.hidden = !(pedals && pedals.checked && layout === "desk");
  var door = document.getElementById("ffc-door");
  var doorBox = document.querySelector("[data-ffc-door]");
  if (doorBox) doorBox.hidden = !(door && door.checked && layout === "cockpit");
}
function ffcCovers(a, b, x, y) {
  return (a + 1e-9 >= x && b + 1e-9 >= y) || (a + 1e-9 >= y && b + 1e-9 >= x);
}
function ffcCard(ok, title, text, warn) {
  var cls = warn ? "fit-warn" : (ok ? "fit-ok" : "fit-no");
  return '<div class="fit-card ' + cls + '"><strong>' + title + "</strong> " + text + "</div>";
}
function updateFlightFit() {
  var box = document.getElementById("ffc-results");
  if (!box) return;
  var flightProblems = [];
  var flightFt = typeof ffcUnits === "function" && ffcUnits() === "ft";
  if (ffcLayout() === "desk") {
    flightProblems = flightFt
      ? imperialProblems("ffc-", ["dw", "dd"], ["desk width", "desk depth"])
      : metricProblems(["ffc-dw", "ffc-dd"], ["Desk width in metres", "Desk depth in metres"]);
    var pedalsBox = document.getElementById("ffc-pedals");
    if (pedalsBox && pedalsBox.checked) {
      flightProblems = flightProblems.concat(metricProblems(["ffc-fw", "ffc-fd"], ["Clear floor width in metres", "Clear floor depth in metres"]));
    }
  } else {
    flightProblems = flightFt
      ? imperialProblems("ffc-", ["cl", "cw"], ["clear length", "clear width"])
      : metricProblems(["ffc-cl", "ffc-cw"], ["Clear length in metres", "Clear width in metres"]);
    var heightElCheck = document.getElementById("ffc-ch");
    if (heightElCheck && String(heightElCheck.value || "").trim() !== "") {
      var heightProblem = numberFieldProblem("ffc-ch", "Clear height in metres");
      if (heightProblem) flightProblems.push(heightProblem);
    }
    var userElCheck = document.getElementById("ffc-uh");
    if (userElCheck && String(userElCheck.value || "").trim() !== "") {
      var userProblem = numberFieldProblem("ffc-uh", "User height in metres");
      if (userProblem) flightProblems.push(userProblem);
    }
    var doorBox = document.getElementById("ffc-door");
    if (doorBox && doorBox.checked) {
      flightProblems = flightProblems.concat(metricProblems(["ffc-door-w", "ffc-door-h"], ["Doorway width in metres", "Doorway height in metres"]));
    }
  }
  if (showMeasureProblems(box, flightProblems)) return;
  var cards = [];
  if (ffcLayout() === "desk") {
    var w = ffcDim("dw");
    var d = ffcDim("dd");
    var yoke = ffcCovers(w, d, 0.464, 0.31);
    cards.push(ffcCard(yoke, "Logitech Flight Yoke, official plan edges 46.4 cm and 31 cm", yoke
      ? "Your desk covers both published plan edges, either way round. Official Logitech pages disagree on which edge is width, so this check does not pick a desk-front width. The yoke clamp is listed separately and is not added here."
      : "Your desk is under the two published yoke plan edges, 46.4 cm and 31 cm. Measure again before you clamp the yoke."));
    var throttle = ffcCovers(w, d, 0.175, 0.175);
    cards.push(ffcCard(throttle, "Logitech throttle quadrant, official 17.5 x 17.5 cm", throttle
      ? "Your desk covers the published throttle size. This check is for the throttle on its own, not for the yoke and throttle side by side."
      : "Your desk is under the published 17.5 x 17.5 cm throttle size."));
    var alpha = ffcCovers(w, d, 0.41, 0.273);
    cards.push(ffcCard(alpha, "Honeycomb Alpha, official 410 mm by 273 mm", alpha
      ? "Your desk covers the published Alpha size. The dimension block re-read on 28 Dec 2026 did not print a clamp size, so leave extra room for the mount."
      : "Your desk is under the published Alpha size of 410 mm by 273 mm."));
    var bravo = ffcCovers(w, d, 0.382, 0.273);
    cards.push(ffcCard(bravo, "Honeycomb Bravo, official 382 mm by 273 mm", bravo
      ? "Your desk covers the published Bravo size. The dimension block re-read on 28 Dec 2026 did not print a clamp size, so leave extra room for the mount."
      : "Your desk is under the published Bravo size of 382 mm by 273 mm."));
    var stick = ffcCovers(w, d, 0.195, 0.195);
    cards.push(ffcCard(stick, "Thrustmaster TCA Sidestick, official 195 x 195 mm", stick
      ? "Your desk covers the published sidestick size."
      : "Your desk is under the published 195 x 195 mm sidestick size."));
    if (w + 1e-9 >= 0.255 && d + 1e-9 >= 0.255) {
      cards.push(ffcCard(true, "Thrustmaster TCA Quadrant, published edges 85, 145 and 255 mm", "Your desk covers 255 mm both ways, so it covers every published edge whichever official label is correct."));
    } else if (w + 1e-9 < 0.085 && d + 1e-9 < 0.085) {
      cards.push(ffcCard(false, "Thrustmaster TCA Quadrant, published edges 85, 145 and 255 mm", "Your desk is under the smallest published edge, 85 mm."));
    } else {
      cards.push(ffcCard(false, "Thrustmaster TCA Quadrant, published edges 85, 145 and 255 mm", "Official Thrustmaster pages disagree on which edge is width, depth or height. This desk does not cover 255 mm both ways, so the checker cannot confirm a fit from the labels alone.", true));
    }
    var pedals = document.getElementById("ffc-pedals");
    if (pedals && pedals.checked) {
      var fw = gfcVal("ffc-fw");
      var fd = gfcVal("ffc-fd");
      var charlie = ffcCovers(fw, fd, 0.498, 0.457);
      cards.push(ffcCard(charlie, "Honeycomb Charlie pedals, official 498 x 457 mm", charlie
        ? "The floor you entered covers the published pedal size. Chair legs and a desk pedestal can still block that floor."
        : "The floor you entered is under the published Charlie size of 498 x 457 mm."));
    }
    cards.push('<p class="room-measure-note">Each control is checked on its own. No minimum desk size is published here.</p>');
  } else {
    var len = ffcDim("cl");
    var wid = ffcDim("cw");
    var fits = ffcCovers(len, wid, 1.53, 0.99);
    cards.push(ffcCard(fits, "Next Level Racing NLR-S018, official 153 x 99 cm", fits
      ? "Your clear floor covers the official cockpit length and width, either way round. The official figure does not include a monitor stand, or space to get in and out."
      : "Your clear floor is under the official NLR-S018 size of 153 cm by 99 cm."));
    var heightEl = document.getElementById("ffc-ch");
    if (heightEl && heightEl.value !== "") {
      var height = gfcVal("ffc-ch");
      var tall = height + 1e-9 >= 1.22;
      cards.push(ffcCard(tall, "NLR-S018 official height 122 cm", tall
        ? "The clear height you entered covers the official 122 cm product height. Seat adjustment and a headset are not in that figure."
        : "The clear height you entered is under the official 122 cm product height."));
    }
    var userEl = document.getElementById("ffc-uh");
    if (userEl && userEl.value !== "") {
      var user = gfcVal("ffc-uh");
      var inRange = user + 1e-9 >= 1.2 && user - 1e-9 <= 2.1;
      cards.push(ffcCard(inRange, "NLR-S018 supported user height 120 to 210 cm", inRange
        ? "The user height you entered is inside the official supported range. This is the maker's range, not a comfort test."
        : "The user height you entered is outside the official supported range of 120 to 210 cm."));
    }
    var door = document.getElementById("ffc-door");
    if (door && door.checked) {
      var dw = gfcVal("ffc-door-w");
      var dh = gfcVal("ffc-door-h");
      var packed = ffcCovers(dw, dh, 1.0, 0.54) && dh + 1e-9 >= 0.48 && dw + 1e-9 >= 0.48;
      cards.push(ffcCard(packed, "NLR-S018 packed box, official 100 x 54 x 48 cm", packed
        ? "The doorway opening you entered can cover the packed box in one orientation. This is the box size, not the assembled cockpit."
        : "The doorway opening you entered does not cover the official packed box of 100 x 54 x 48 cm in a simple orientation check. We do not publish a standard UK door width."));
    }
    cards.push('<p class="room-measure-note">Official NLR-S018 figures only. Boeing editions are separate variants and are not sized here.</p>');
  }
  box.innerHTML = cards.join("");
}
document.addEventListener("input", function (e) {
  if (!e.target) return;
  var id = e.target.id || "";
  if (id.indexOf("ffc-") === 0) {
    if (/-ft$|-in$/.test(id)) {
      var dim = id.replace(/^ffc-/, "").replace(/-ft$|-in$/, "");
      ffcImperialDirty[dim] = true;
      ffcSyncFromImperial();
    } else if (id === "ffc-dw" || id === "ffc-dd" || id === "ffc-cl" || id === "ffc-cw") ffcSyncFromMetres();
    updateFlightFit();
  }
});
document.addEventListener("change", function (e) {
  if (!e.target) return;
  if (e.target.name === "ffc-units") {
    if (e.target.value === "ft") ffcSyncFromMetres();
    else ffcSyncFromImperial();
    ffcApplyPanels();
    updateFlightFit();
  }
  if (e.target.name === "ffc-layout" || e.target.id === "ffc-pedals" || e.target.id === "ffc-door") {
    ffcApplyPanels();
    updateFlightFit();
  }
});
if (document.getElementById("flight-fit-checker")) {
  ffcSyncFromMetres();
  ffcApplyPanels();
  updateFlightFit();
}

/* Saved set-up plan: official figures already used by the room checkers. Browser storage only. */
function spKind() {
  var el = document.querySelector('input[name="sp-kind"]:checked');
  return el ? el.value : "golf";
}
function spFmt(metres) {
  var ft = metres * 3.28084;
  return metres.toFixed(2) + " m (" + ft.toFixed(1) + " ft)";
}
function spCard(cls, title, text) {
  return '<div class="fit-card ' + cls + '"><strong>' + title + "</strong> " + text + "</div>";
}
function spFields() {
  var kind = spKind();
  if (kind === "golf") return [["sp-golf-h", "Ceiling height in metres"], ["sp-golf-w", "Room width in metres"], ["sp-golf-d", "Room depth in metres"]];
  if (kind === "racing") return [["sp-race-l", "Clear length in metres"], ["sp-race-w", "Clear width in metres"]];
  if (kind === "flight-desk") return [["sp-desk-w", "Desk width in metres"], ["sp-desk-d", "Desk depth in metres"]];
  return [["sp-floor-l", "Clear length in metres"], ["sp-floor-w", "Clear width in metres"]];
}
function spShowKind() {
  var kind = spKind();
  document.querySelectorAll("[data-sp-kind]").forEach(function (panel) {
    panel.hidden = panel.getAttribute("data-sp-kind") !== kind;
  });
}
function spProblems() {
  return metricProblems(spFields().map(function (row) { return row[0]; }), spFields().map(function (row) { return row[1]; }));
}
function spVal(id) {
  return Number(document.getElementById(id).value);
}
function spCovers(a, b, x, y) {
  return (a + 1e-9 >= x && b + 1e-9 >= y) || (a + 1e-9 >= y && b + 1e-9 >= x);
}
function updateSetupPlan() {
  var box = document.getElementById("setup-plan-results");
  if (!box) return false;
  spShowKind();
  var problems = spProblems();
  if (showMeasureProblems(box, problems)) return false;
  var kind = spKind();
  var cards = [];
  if (kind === "golf") {
    var h = spVal("sp-golf-h");
    var w = spVal("sp-golf-w");
    var d = spVal("sp-golf-d");
    cards.push(spCard(h >= 3.05 ? "fit-ok" : h >= 2.74 ? "fit-warn" : "fit-no", "Ceiling " + spFmt(h),
      h >= 3.05 ? "Meets SkyTrak's 10 ft (3.05 m) ample clearance figure."
        : h >= 2.74 ? "Meets the 9 ft (2.74 m) figure discussed by SkyTrak and Rapsodo. Taller golfers may need more."
        : "Under 2.74 m (9 ft). A full driver swing may hit the ceiling, a beam or a garage door track."));
    cards.push(spCard(w >= 3.66 ? "fit-ok" : "fit-warn", "Width " + spFmt(w),
      w >= 3.66 ? "Meets SkyTrak's generally suggested 12 ft (3.66 m) width."
        : "Under SkyTrak's generally suggested 12 ft (3.66 m) width."));
    cards.push(spCard(d >= 4.57 ? "fit-ok" : "fit-no", "Depth " + spFmt(d),
      d >= 5.18 ? "Meets SkyTrak's 17 ft (5.18 m) comfortable room depth, from SkyTrak's experience."
        : d >= 4.57 ? "Meets or is close to Rapsodo's official little more than 15 ft (about 4.57 m) indoor total. A beside-the-ball camera unit does not need that space behind the golfer."
        : "Under a little more than 15 ft (about 4.57 m). Tight for the official Rapsodo MLM2PRO indoor total. A beside-the-ball camera unit does not need that space behind the golfer."));
  } else if (kind === "racing") {
    var len = spVal("sp-race-l");
    var wid = spVal("sp-race-w");
    [
      ["Grefinity wheel stand, listed 57.4 x 48 cm", 0.574, 0.48],
      ["Playseat Challenge ActiFit, official 136 x 54 cm", 1.36, 0.54],
      ["Next Level Racing F-GT, official GT 140 x 60 cm", 1.40, 0.60],
      ["Next Level Racing F-GT, official Formula 170 x 60 cm", 1.70, 0.60]
    ].forEach(function (rig) {
      var fits = len + 1e-9 >= rig[1] && wid + 1e-9 >= rig[2];
      cards.push(spCard(fits ? "fit-ok" : "fit-no", rig[0], fits
        ? "Your clear floor covers this footprint. Space to get in and out is not in the official figure."
        : "Your clear floor is under this footprint."));
    });
  } else if (kind === "flight-desk") {
    var dw = spVal("sp-desk-w");
    var dd = spVal("sp-desk-d");
    var yoke = spCovers(dw, dd, 0.464, 0.31);
    cards.push(spCard(yoke ? "fit-ok" : "fit-no", "Logitech Flight Yoke, official plan edges 46.4 cm and 31 cm", yoke
      ? "Your desk covers both published plan edges, either way round. Official Logitech pages disagree on which edge is width."
      : "Your desk is under the two published yoke plan edges, 46.4 cm and 31 cm."));
    var alpha = spCovers(dw, dd, 0.41, 0.273);
    cards.push(spCard(alpha ? "fit-ok" : "fit-no", "Honeycomb Alpha, official 410 mm by 273 mm", alpha
      ? "Your desk covers the published Alpha size. Leave extra room for the mount."
      : "Your desk is under the published Alpha size of 410 mm by 273 mm."));
    cards.push('<p class="room-measure-note">Each control is checked on its own. No minimum desk size is published here.</p>');
  } else {
    var fl = spVal("sp-floor-l");
    var fw = spVal("sp-floor-w");
    var cockpit = spCovers(fl, fw, 1.53, 0.99);
    cards.push(spCard(cockpit ? "fit-ok" : "fit-no", "Next Level Racing NLR-S018, official 153 x 99 cm", cockpit
      ? "Your clear floor covers the official cockpit length and width, either way round. The official figure does not include a monitor stand."
      : "Your clear floor is under the official NLR-S018 size of 153 cm by 99 cm."));
  }
  box.innerHTML = cards.join("");
  return true;
}
function spStore() {
  var data = { kind: spKind() };
  spFields().forEach(function (row) {
    var el = document.getElementById(row[0]);
    data[row[0]] = el ? el.value : "";
  });
  return data;
}
function spRestore(data) {
  if (!data || !data.kind) return;
  var radio = document.querySelector('input[name="sp-kind"][value="' + data.kind + '"]');
  if (radio) radio.checked = true;
  Object.keys(data).forEach(function (key) {
    var el = document.getElementById(key);
    if (el) el.value = data[key];
  });
}
if (document.getElementById("setup-plan")) {
  var saved = null;
  try { saved = JSON.parse(localStorage.getItem("homesimpro-setup-plan") || "null"); } catch (err) { saved = null; }
  if (saved) spRestore(saved);
  updateSetupPlan();
  if (saved) {
    var statusEl = document.getElementById("sp-status");
    if (statusEl) statusEl.textContent = "Loaded the plan saved in this browser.";
  }
  document.getElementById("setup-plan").addEventListener("input", updateSetupPlan);
  document.getElementById("setup-plan").addEventListener("change", updateSetupPlan);
  document.getElementById("sp-save").addEventListener("click", function () {
    var status = document.getElementById("sp-status");
    if (!updateSetupPlan()) {
      if (status) status.textContent = "The plan was not saved. Enter each required measurement first.";
      return;
    }
    try {
      localStorage.setItem("homesimpro-setup-plan", JSON.stringify(spStore()));
      if (status) status.textContent = "Plan saved in this browser only.";
    } catch (err) {
      if (status) status.textContent = "This browser did not allow the plan to be saved.";
    }
  });
  document.getElementById("sp-print").addEventListener("click", function () {
    if (!updateSetupPlan()) return;
    window.print();
  });
  document.getElementById("sp-clear").addEventListener("click", function () {
    try { localStorage.removeItem("homesimpro-setup-plan"); } catch (err) {}
    ["sp-golf-h", "sp-golf-w", "sp-golf-d", "sp-race-l", "sp-race-w", "sp-desk-w", "sp-desk-d", "sp-floor-l", "sp-floor-w"].forEach(function (id) {
      var el = document.getElementById(id);
      if (el) el.value = "";
    });
    updateSetupPlan();
    var status = document.getElementById("sp-status");
    if (status) status.textContent = "Saved plan cleared from this browser.";
  });
}

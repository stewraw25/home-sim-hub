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
        hits.length === 1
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
  var w = parseFloat(input.value);
  if (!w || w < 1 || w > 5) {
    out.innerHTML = "<p>Enter an image width between 1 and 5 metres.</p>";
    return;
  }
  function metres(n) {
    return n.toFixed(2) + " m";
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
    ceilText = "Meets SkyTrak's 10 ft (3.05 m) figure for typically ample clearance. Good for full driver swings.";
  } else if (h >= 2.74) {
    ceilCls = "fit-warn";
    if (height === "under") {
      ceilText = "Meets 9 ft (2.74 m). Rapsodo says this may suit golfers about 5 ft 8 in and under. Do a slow swing test.";
    } else {
      ceilText = "Between 9 ft (2.74 m) and 10 ft (3.05 m). Rapsodo says taller golfers may need 10 or 11 ft. Do a slow swing test.";
    }
  } else {
    ceilCls = "fit-no";
    ceilText = "Under 9 ft (2.74 m). A full driver swing is likely to hit the ceiling. Consider irons-only practice or a taller room.";
  }
  cards.push('<div class="fit-card ' + ceilCls + '"><strong>Ceiling: ' + gfcFmtEntered(h) + '</strong> ' + ceilText + '</div>');
  
  // Width verdict
  var widthCls, widthText;
  if (w >= needW) {
    widthCls = "fit-ok";
    widthText = "Meets SkyTrak's suggested 12 ft (3.66 m)" + (hand === "both" ? " plus extra for left- and right-handed golfers" : "") + ". Room for enclosure and swing.";
  } else if (w >= 3.0) {
    widthCls = "fit-warn";
    widthText = "Under 12 ft (3.66 m). May work with a narrower screen, but check swing clearance carefully.";
  } else {
    widthCls = "fit-no";
    widthText = "Under 3 m (10 ft). Very tight for safe swings. Consider whether a golf bay is practical here.";
  }
  cards.push('<div class="fit-card ' + widthCls + '"><strong>Width: ' + gfcFmtEntered(w) + '</strong> ' + widthText + '</div>');
  
  // Launch monitor recommendation
  var monCls, monTitle, monText;
  if (d >= radarDepth && w >= needW) {
    monCls = "fit-ok";
    monTitle = "Either radar or camera suits this room";
    monText = "Depth of " + gfcFmtEntered(d) + " meets Rapsodo's 15 ft+ (4.57 m) indoor total. Both behind-the-ball radar (Garmin R10, Rapsodo) and beside-the-ball camera (SkyTrak, Garmin R50) can work.";
  } else if (d >= 3.5 && w >= 3.0) {
    monCls = "fit-warn";
    monTitle = "Camera (beside ball) recommended";
    monText = "Depth of " + gfcFmtEntered(d) + " is tight for radar units. A camera launch monitor beside the ball (SkyTrak, Garmin R50, Square Golf) does not need room behind the golfer.";
  } else {
    monCls = "fit-no";
    monTitle = "Space is tight for a full simulator";
    monText = "Consider a practice net for the garden, or measure a larger room. Indoor simulators typically need more space than this.";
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

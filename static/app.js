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

function updateRoomFit() {
  var box = document.getElementById("room-fit-results");
  if (!box) return;
  var h = roomVal("rm-h");
  var w = roomVal("rm-w");
  var d = roomVal("rm-d");
  var swing = roomChoice("rm-swing", "driver");
  var mon = roomChoice("rm-monitor", "either");
  var hands = roomChoice("rm-hands", "one");

  // Official figures already cited on the room size guide (metres):
  // SkyTrak 9 ft / 10 ft ceiling (2.74 / 3.05 m); Rapsodo 9 ft may suit ~5 ft 8 in, taller may need 10–11 ft.
  // Garmin R10: 1.8–2.4 m behind + at least 2.4 m ball flight.
  // Rapsodo MLM2PRO: a little more than 14 ft (~4.27 m) total indoors.
  // SkyTrak: 10 x 10 ft (3.05 x 3.05 m) minimum unobstructed; 12 ft (3.66 m) width more spacious;
  //   add 1–2 ft (0.30–0.61 m) if left- and right-handed golfers share the bay;
  //   16–17 ft (4.88–5.18 m) depth for a comfortable / Studio 10 enclosure.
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

  var widthOk = w >= 3.05 + extraW;
  var widthComfy = w >= 3.66 + extraW;
  var widthNote;
  var widthCls;
  if (widthComfy) {
    widthCls = "fit-ok";
    widthNote = "Meets SkyTrak's 12 ft (3.66 m) more spacious width figure";
  } else if (widthOk) {
    widthCls = "fit-warn";
    widthNote = "Meets SkyTrak's 10 ft (3.05 m) minimum unobstructed width, but is under the 12 ft (3.66 m) more spacious figure";
  } else {
    widthCls = "fit-no";
    widthNote = "Under SkyTrak's 10 ft (3.05 m) minimum unobstructed width";
  }
  if (hands === "both") {
    widthNote += ". SkyTrak suggests adding 1 to 2 ft (0.30 to 0.61 m) if left- and right-handed golfers share the bay; this check adds 0.30 m.";
  } else {
    widthNote += ".";
  }

  var radarCls, radarNote;
  if (d >= 4.8 && widthOk) {
    radarCls = "fit-ok";
    radarNote = "Depth meets the Garmin R10 layout (1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight) and Rapsodo's 'little more than 14 ft' (~4.3 m+) indoor total.";
  } else if (d >= 4.3) {
    radarCls = "fit-warn";
    radarNote = "Close to Rapsodo's ~4.3 m indoor total. Check the exact net or screen clearance and the 1.8 to 2.4 m Garmin R10 needs behind the tee.";
  } else {
    radarCls = "fit-no";
    radarNote = "Under ~4.3 m depth: tight for a behind-the-ball radar unit indoors. A beside-the-ball camera unit does not need that space behind the golfer.";
  }

  var camCls, camNote;
  if (d >= 3.66 && widthOk) {
    camCls = "fit-ok";
    camNote = "Clears SkyTrak's 10 ft x 10 ft (3.05 x 3.05 m) minimum unobstructed area. You still need ball-to-screen space and the screen maker's gap behind the fabric.";
  } else if (d >= 3.05 && w >= 2.8) {
    camCls = "fit-warn";
    camNote = "Near SkyTrak's 10 ft x 10 ft (3.05 x 3.05 m) minimum unobstructed area. Measure the swing carefully, especially if the bay will be shared.";
  } else {
    camCls = "fit-no";
    camNote = "Under SkyTrak's 10 ft (3.05 m) unobstructed length or width. Check whether a full swing clears the walls before you install a net or enclosure.";
  }

  var bayCls, bayNote;
  if (d >= 4.88 && widthOk && h >= 2.74) {
    bayCls = "fit-ok";
    bayNote = "Meets SkyTrak's 16 ft (4.88 m) Studio 10 minimum depth and is in the 16 to 17 ft range it describes as a comfortable projected set-up, subject to width and ceiling.";
  } else {
    bayCls = "fit-warn";
    bayNote = "Smaller than SkyTrak's 16 to 17 ft (4.88 to 5.18 m) comfortable enclosure guidance. A compact net plus a beside-the-ball camera unit may fit more easily.";
  }

  var cards = [
    '<div class="fit-card ' + ceilCls + '"><strong>Ceiling (' + h.toFixed(2) + " m)</strong>" + ceilNote + "</div>",
    '<div class="fit-card ' + widthCls + '"><strong>Width (' + w.toFixed(2) + " m)</strong>" + widthNote + "</div>",
  ];
  if (mon === "radar" || mon === "either") {
    cards.push('<div class="fit-card ' + radarCls + '"><strong>Behind-the-ball radar (depth ' + d.toFixed(2) + " m)</strong>" + radarNote + "</div>");
  }
  if (mon === "camera" || mon === "either") {
    cards.push('<div class="fit-card ' + camCls + '"><strong>Beside-the-ball camera (depth ' + d.toFixed(2) + " m)</strong>" + camNote + "</div>");
  }
  if (mon === "camera" || mon === "either") {
    cards.push('<div class="fit-card ' + bayCls + '"><strong>Full projected enclosure</strong>' + bayNote + "</div>");
  }
  box.innerHTML = cards.join("");
}

document.addEventListener("input", function (e) {
  if (!e.target) return;
  if (e.target.id === "rm-h" || e.target.id === "rm-w" || e.target.id === "rm-d") updateRoomFit();
  if (e.target.name === "rm-swing" || e.target.name === "rm-monitor" || e.target.name === "rm-hands") updateRoomFit();
  if (e.target.closest && e.target.closest("#budget-calculator")) updateBudget();
});
document.addEventListener("change", function (e) {
  if (!e.target) return;
  if (e.target.name === "rm-swing" || e.target.name === "rm-monitor" || e.target.name === "rm-hands") updateRoomFit();
  if (e.target.closest && e.target.closest("#budget-calculator")) updateBudget();
});
if (document.getElementById("room-fit-results")) updateRoomFit();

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

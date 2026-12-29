(function () {
  "use strict";
  var DATA = [];
  var state = { cat: "__all__", sort: "default", page: 1, pageSize: 6, cart: {}, seq: 0 };
  var CAT_ZH = { __all__: "全部" };

  function el(id) { return document.getElementById(id); }

  function filtered() {
    return DATA.filter(function (d) {
      return state.cat === "__all__" || d.cat === state.cat;
    });
  }

  function sorted(list) {
    var arr = list.slice();
    if (state.sort === "price_asc") { arr.sort(function (a, b) { return a.price_fen - b.price_fen; }); }
    else if (state.sort === "price_desc") { arr.sort(function (a, b) { return b.price_fen - a.price_fen; }); }
    else if (state.sort === "name_asc") { arr.sort(function (a, b) { return a.name < b.name ? -1 : (a.name > b.name ? 1 : 0); }); }
    return arr;
  }

  function pages(list) { return Math.max(1, Math.ceil(list.length / state.pageSize)); }

  function renderCats() {
    var sel = el("catSel");
    sel.innerHTML = "";
    var all = document.createElement("option");
    all.value = "__all__"; all.textContent = "全部"; sel.appendChild(all);
    DATA.map(function (d) { return d.cat; }).filter(function (c, i, a) { return a.indexOf(c) === i; })
      .forEach(function (c) {
        var o = document.createElement("option");
        o.value = c; o.textContent = c; sel.appendChild(o);
      });
  }

  function renderRows() {
    var list = sorted(filtered());
    var tp = pages(list);
    if (state.page > tp) { state.page = tp; }
    var start = (state.page - 1) * state.pageSize;
    var slice = list.slice(start, start + state.pageSize);
    var tb = el("rows");
    tb.innerHTML = "";
    slice.forEach(function (d) {
      var tr = document.createElement("tr");
      tr.setAttribute("data-code", d.code);
      tr.setAttribute("data-price-fen", String(d.price_fen));
      tr.innerHTML = "<td>" + d.code + "</td><td>" + d.name + "</td><td>" + d.cat + "</td><td>" + d.spec
        + "</td><td>" + (d.price_fen / 100).toFixed(2) + "</td>"
        + "<td><button type='button' class='addBtn' data-code='" + d.code + "'>"
        + (d.on_sale ? "加入询价" : "已停售") + "</button></td>";
      var btn = tr.querySelector("button");
      if (!d.on_sale) { btn.disabled = true; }
      tb.appendChild(tr);
    });
    el("tbl").hidden = slice.length === 0;
    el("empty").hidden = slice.length !== 0;
    el("pageInfo").textContent = "第 " + state.page + "/" + tp + " 页（共 " + list.length + " 条）";
    el("prevBtn").disabled = state.page <= 1;
    el("nextBtn").disabled = state.page >= tp;
    var codes = Object.keys(state.cart);
    var n = codes.reduce(function (s, k) { return s + state.cart[k]; }, 0);
    el("cart").textContent = n ? ("已加入询价：" + n + " 项 " + codes.join(" ")) : "";
  }

  function renderCards() {
    el("cardAbout").textContent = "鼎厨不锈钢设备有限公司成立于 2008 年（虚构企业，仅作题目示例）。";
    el("cardProducts").textContent = "共 " + DATA.length + " 个型号，覆盖 " + el("catSel").options.length + " 个品类。";
  }

  function validate() {
    var errs = [];
    var c = el("fCompany").value.trim();
    var p = el("fContact").value.trim();
    var m = el("fPhone").value.trim();
    if (!c) { errs.push("请填写公司名称"); }
    if (!p) { errs.push("请填写联系人"); }
    if (!/^1\d{10}$/.test(m)) { errs.push("请填写 11 位手机号"); }
    return errs;
  }

  function onSubmit(ev) {
    ev.preventDefault();
    var errs = validate();
    if (errs.length) {
      el("formErr").textContent = errs.join("；");
      el("receipt").hidden = true;
      return;
    }
    el("formErr").textContent = "";
    state.seq += 1;
    var no = "RCPT-20261228-" + String(state.seq).padStart(4, "0");
    el("receipt").textContent = "回执号：" + no + "（已收到您的询价，我们将尽快联系您）";
    el("receipt").setAttribute("data-receipt", no);
    el("receipt").hidden = false;
    el("inqForm").reset();
  }

  function init() {
    renderCats();
    el("catSel").addEventListener("change", function () { state.cat = this.value; state.page = 1; renderRows(); });
    el("sortSel").addEventListener("change", function () { state.sort = this.value; state.page = 1; renderRows(); });
    el("prevBtn").addEventListener("click", function () { if (state.page > 1) { state.page -= 1; renderRows(); } });
    el("nextBtn").addEventListener("click", function () { state.page += 1; renderRows(); });
    el("rows").addEventListener("click", function (ev) {
      var b = ev.target.closest(".addBtn");
      if (!b || b.disabled) { return; }
      var code = b.getAttribute("data-code");
      state.cart[code] = (state.cart[code] || 0) + 1;
      renderRows();
    });
    el("inqForm").addEventListener("submit", onSubmit);
  }

  fetch("../data.json").then(function (r) { return r.json(); }).then(function (d) {
    DATA = d;
    init();
    renderCards();
    renderRows();
  });
})();

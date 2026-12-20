/* azartz demo — shared data layer for the website hub, online shop and POS.
   All three pages run on the same origin and read/write one store, so a sale in the
   POS changes stock in the shop at once, and an online order lands in the POS inbox.
   In production this file is replaced by Supabase tables (products, orders, sales,
   customers, codes, gift_cards, holds, expenses) with the same shapes. */
window.AZ = (() => {
  const KEY = "azartz-demo-v2", RATE = 400, PT_EARN = 1, PT_VAL = 0.05; // 1 point per €1, 1 point = €0.05
  const IMG = "../assets/img/";
  const ZONES = [{ id: "pickup", fee: 0 }, { id: "hu", fee: 15, free: 500 }, { id: "eu", fee: 39 }, { id: "eur", fee: 69 }];
  const LOCS = ["showroom", "warehouse", "exhibition"];
  const LIB = ["rug", "rug2", "kilim", "pateh", "termeh", "copper", "minakari", "firouzeh", "malileh", "turquoise", "khatam", "lalejin"];
  const P = (id, sku, cat, price, cost, stock, unique, owner, loc, size, img, name, mat, orig, desc, extra) =>
    Object.assign({ id, sku, barcode: sku, cat, price, cost, stock, unique, owner, loc, size, img: IMG + img + ".webp", vis: true, name, mat, orig, desc }, extra || {});
  const SEED = [
    P("rug", "AZ-RUG-0001", "rugs", 4800, 2900, 1, true, "consign", "showroom", "300 × 200 cm", "rug",
      { en: "Isfahan medallion rug", hu: "Iszfaháni medalionos szőnyeg", fa: "فرش ترنج‌دار اصفهان" },
      { en: "Wool and silk on cotton", hu: "Gyapjú és selyem pamut alapon", fa: "پشم و ابریشم روی چله‌ی پنبه" },
      { en: "Isfahan", hu: "Iszfahán", fa: "اصفهان" },
      { en: "A cream field with a red and indigo medallion and scrolling vines, framed by a deep blue border. Hand-knotted in wool with silk highlights, it suits a living or dining room and grows softer with use.", hu: "Krémszínű mező piros és indigó medalionnal és indás mintával, mélykék bordűrrel keretezve. Gyapjúból, selyem kiemelésekkel, kézzel csomózva; nappaliba vagy étkezőbe ideális, és használattal egyre puhább.", fa: "زمینه‌ی کرم با ترنج قرمز و لاجوردی و نقش اسلیمی، در حاشیه‌ای سرمه‌ای. با پشم و جلوه‌های ابریشم دستباف شده، برای پذیرایی یا ناهارخوری مناسب است و با گذر زمان نرم‌تر می‌شود." },
      { imgs: [IMG + "rug.webp", IMG + "rug2.webp"], knots: "≈ 400 000 / m²", age: "2021", tech: "hand-knotted" }),
    P("kilim", "AZ-KIL-0001", "kilims", 680, 380, 1, true, "consign", "showroom", "180 × 110 cm", "kilim",
      { en: "Qashqai kilim", hu: "Kaskai kilim", fa: "گلیم قشقایی" },
      { en: "Wool, flat-woven", hu: "Gyapjú, síkszövés", fa: "پشم، بافت تخت" },
      { en: "Fars", hu: "Fársz", fa: "فارس" },
      { en: "Bold diamonds in madder red, saffron and indigo, woven flat by nomadic weavers of Fars. Light and reversible, it works on a floor, a sofa or a wall.", hu: "Merész rombuszok buzérpiros, sáfrány és indigó színekben, Fársz nomád takácsainak síkszövésével. Könnyű és kétoldalas: padlóra, kanapéra vagy falra is.", fa: "لوزی‌های پررنگ به رنگ روناسی، زعفرانی و نیلی، بافته‌ی عشایر فارس. سبک و دورو است و روی زمین، مبل یا دیوار جلوه می‌کند." },
      { age: "2019", tech: "flat-woven" }),
    P("pateh", "AZ-TEX-0001", "textiles", 390, 210, 1, true, "own", "exhibition", "120 × 80 cm", "pateh",
      { en: "Kerman pateh embroidery", hu: "Kermáni pate hímzés", fa: "پته‌ی کرمان" },
      { en: "Wool thread on wool", hu: "Gyapjúfonal gyapjúalapon", fa: "نخ پشمی روی پارچه‌ی پشمی" },
      { en: "Kerman", hu: "Kermán", fa: "کرمان" },
      { en: "Wool thread stitched over every centimetre of a woollen base, in the boteh (paisley) patterns of Kerman. Use it as a table runner or a wall piece.", hu: "Gyapjúalapon minden centimétert gyapjúfonallal öltve, Kermán boteh (paisley) mintáival. Asztali futóként vagy falidíszként is.", fa: "سراسر پارچه‌ی پشمی با نخ پشمی سوزن‌دوزی شده، با نقش بته‌جقه‌ی کرمان. برای رومیزی یا تابلوی دیواری." },
      { tech: "hand-embroidered" }),
    P("termeh", "AZ-TEX-0002", "textiles", 230, 120, 4, false, "own", "warehouse", "140 × 140 cm", "termeh",
      { en: "Yazd termeh tablecloth", hu: "Jazdi terme abrosz", fa: "رومیزی ترمه‌ی یزد" },
      { en: "Woven termeh", hu: "Szőtt terme", fa: "ترمه‌ی بافته" },
      { en: "Yazd", hu: "Jazd", fa: "یزد" },
      { en: "Termeh is woven with many coloured wefts to build the boteh pattern, a textile once made for royal courts. A tablecloth for four to six people.", hu: "A termét sokszínű vetülékkel szövik a boteh mintához; egykor királyi udvaroknak készült. Abrosz négy-hat főre.", fa: "ترمه با پودهای رنگارنگ بافته می‌شود تا نقش بته‌جقه شکل بگیرد؛ پارچه‌ای که روزگاری برای دربارها بافته می‌شد. رومیزی برای ۴ تا ۶ نفر." }),
    P("copper", "AZ-MET-0001", "metal", 290, 150, 3, false, "own", "showroom", "32 cm", "copper",
      { en: "Hand-hammered copper set", hu: "Kézzel kalapált rézkészlet", fa: "سرویس مس چکشی" },
      { en: "Solid copper, tin-lined", hu: "Tömör réz, belül ónozva", fa: "مس یکپارچه، داخل سفیدشده" },
      { en: "Isfahan", hu: "Iszfahán", fa: "اصفهان" },
      { en: "A jug, two lidded pots and a serving pan, each beaten by hand from solid copper and tin-lined inside for food. A warm centrepiece for the kitchen or the table.", hu: "Egy kancsó, két fedeles edény és egy tálaló serpenyő, tömör rézből kézzel kalapálva, belül ónozva, így ételhez is használható. Meleg dísze a konyhának és az asztalnak.", fa: "یک پارچ، دو قابلمه‌ی دردار و یک تابه‌ی سرو، همه از مس یکپارچه و با چکش دست ساخته شده و داخلشان سفید شده تا برای غذا مناسب باشد." }),
    P("minakari", "AZ-MET-0002", "metal", 340, 170, 2, false, "consign", "showroom", "30 cm · 25 cm", "minakari",
      { en: "Minakari plate and vase", hu: "Minakari tányér és váza", fa: "بشقاب و گلدان میناکاری" },
      { en: "Enamel on copper", hu: "Zománc rézen", fa: "مینا روی مس" },
      { en: "Isfahan", hu: "Iszfahán", fa: "اصفهان" },
      { en: "Birds and blossoms painted in enamel on copper, then fired again and again until the blues glow like glass. Plate with a stand, and a matching vase.", hu: "Madarak és virágok rézre festett zománccal, többször kiégetve, amíg a kékek üvegként nem ragyognak. Tányér állvánnyal és hozzá illő váza.", fa: "نقش پرنده و گل با لعاب مینا روی مس که بارها در کوره پخته می‌شود تا آبی‌ها مثل شیشه بدرخشند. بشقاب با پایه و گلدانی هم‌خوان." }),
    P("firouzeh", "AZ-MET-0003", "metal", 420, 230, 2, false, "consign", "exhibition", "32 cm", "firouzeh",
      { en: "Turquoise-inlay vase and sugar bowl", hu: "Firuzekubi váza és cukortartó", fa: "گلدان و قندان فیروزه‌کوب" },
      { en: "Copper, turquoise, brass", hu: "Réz, türkiz, sárgaréz", fa: "مس، فیروزه، برنج" },
      { en: "Isfahan", hu: "Iszfahán", fa: "اصفهان" },
      { en: "Hundreds of small turquoise stones set by hand into copper, with polished brass rims. A pair that catches the light on a shelf or a side table.", hu: "Több száz apró türkizkő kézzel rézbe illesztve, polírozott sárgaréz peremmel. Polcon vagy kisasztalon is fénylik ez a páros.", fa: "صدها سنگ کوچک فیروزه که با دست روی مس نشانده شده، با لبه‌های برنجی صیقلی. جفتی که روی طاقچه یا میز کناری نور را می‌گیرد." }),
    P("malileh", "AZ-JEW-0001", "jewel", 260, 120, 4, false, "own", "showroom", "5 cm", "malileh",
      { en: "Silver filigree pendant and earrings", hu: "Ezüst filigrán medál és fülbevaló", fa: "گردنبند و گوشواره‌ی ملیله‌ی نقره" },
      { en: "Sterling silver 925", hu: "925-ös ezüst", fa: "نقره‌ی ۹۲۵" },
      { en: "Zanjan", hu: "Zandzsán", fa: "زنجان" },
      { en: "Fine silver wire twisted and soldered into a flower, the malileh craft of Zanjan. Comes in a gift box.", hu: "Vékony ezüstszál virággá sodorva és forrasztva: Zandzsán malile mestersége. Díszdobozban.", fa: "مفتول‌های ظریف نقره که تاب داده و به شکل گل لحیم شده‌اند؛ هنر ملیله‌ی زنجان. همراه با جعبه‌ی هدیه." }),
    P("turquoise", "AZ-JEW-0002", "jewel", 310, 160, 3, false, "own", "showroom", "—", "turquoise",
      { en: "Neyshabur turquoise ring and pendant", hu: "Nisápuri türkiz gyűrű és medál", fa: "انگشتر و مدال فیروزه‌ی نیشابور" },
      { en: "Turquoise, engraved silver", hu: "Türkiz, vésett ezüst", fa: "فیروزه، نقره‌ی قلم‌زنی" },
      { en: "Neyshabur", hu: "Nisápur", fa: "نیشابور" },
      { en: "Sky-blue turquoise from Neyshabur in hand-engraved silver settings. The ring can be resized on request.", hu: "Égkék nisápuri türkiz kézzel vésett ezüst foglalatban. A gyűrű mérete kérésre igazítható.", fa: "فیروزه‌ی آسمانی نیشابور در قاب نقره‌ی قلم‌زنی‌شده. سایز انگشتر به سفارش تنظیم می‌شود." }),
    P("khatam", "AZ-WOD-0001", "wood", 180, 85, 5, false, "own", "warehouse", "13 × 18 cm", "khatam",
      { en: "Khatam frame and jewellery box", hu: "Hátam képkeret és ékszerdoboz", fa: "قاب عکس و جعبه‌ی خاتم" },
      { en: "Wood, bone and brass marquetry", hu: "Fa, csont és sárgaréz intarzia", fa: "خاتم‌کاری چوب، استخوان و برنج" },
      { en: "Shiraz", hu: "Siráz", fa: "شیراز" },
      { en: "Thousands of tiny triangles of wood, bone and brass assembled into star patterns, the khatam marquetry of Shiraz. The frame holds a 13 × 18 cm photo.", hu: "Fából, csontból és sárgarézből készült apró háromszögek ezrei csillagmintává illesztve: Siráz hátam intarziája. A keret 13 × 18 cm-es fotóhoz való.", fa: "هزاران مثلث ریز از چوب، استخوان و برنج که به نقش ستاره کنار هم چیده شده؛ خاتم‌کاری شیراز. قاب برای عکس ۱۳ × ۱۸ سانتی‌متر." }),
    P("lalejin", "AZ-WOD-0002", "wood", 150, 70, 4, false, "own", "warehouse", "6 pcs", "lalejin",
      { en: "Lalejin turquoise pottery set", hu: "Lalejini kerámiakészlet", fa: "سرویس سفال لالجین" },
      { en: "Glazed ceramic, food-safe", hu: "Mázas kerámia, élelmiszerbiztos", fa: "سفال لعابی، مناسب مواد غذایی" },
      { en: "Lalejin, Hamadan", hu: "Lalejin, Hamadán", fa: "لالجین همدان" },
      { en: "A jug, a plate and four bowls in the deep turquoise glaze of Lalejin near Hamadan, decorated by hand.", hu: "Egy kancsó, egy tál és négy tálka a Hamadán melletti Lalejin mélytürkiz mázával, kézzel díszítve.", fa: "یک پارچ، یک بشقاب و چهار کاسه با لعاب فیروزه‌ای سفال لالجین همدان، با نقش دستی." })
  ];

  /* sample history so the reports are not empty */
  function history(now) {
    let r = 7; const rnd = () => (r = (r * 16807) % 2147483647) / 2147483647;
    const day = 864e5, custs = [
      { id: "c1", name: "Anna Kovács", phone: "+36 30 111 2233", email: "anna.kovacs@example.com", pts: 240, note: "Likes minakari. Wants a runner for a 4 m hallway.", since: now - 200 * day, optout: false },
      { id: "c2", name: "Reza Ahmadi", phone: "+36 20 444 5566", email: "reza.ahmadi@example.com", pts: 610, note: "Collector. Ask before new Isfahan rugs arrive.", since: now - 320 * day, optout: false },
      { id: "c3", name: "Julia Weber", phone: "+43 660 123 4567", email: "julia.weber@example.com", pts: 120, note: "Vienna. Prefers video viewing.", since: now - 90 * day, optout: false },
      { id: "c4", name: "Péter Nagy", phone: "+36 70 222 3344", email: "peter.nagy@example.com", pts: 80, note: "", since: now - 40 * day, optout: true },
      { id: "c5", name: "Sara Karimi", phone: "+36 30 555 6677", email: "sara.karimi@example.com", pts: 350, note: "Gift buyer for corporate clients.", since: now - 150 * day, optout: false }
    ];
    const pool = SEED.filter(p => !p.unique);
    const gone = [
      { id: "h-kashan", sku: "AZ-RUG-0007", cat: "rugs", price: 2400, cost: 1500, owner: "consign", name: { en: "Kashan rug 200 × 140", hu: "Kásáni szőnyeg 200 × 140", fa: "فرش کاشان ۲۰۰ × ۱۴۰" } },
      { id: "h-gabbeh", sku: "AZ-RUG-0004", cat: "rugs", price: 1150, cost: 640, owner: "own", name: { en: "Gabbeh rug 170 × 120", hu: "Gabbeh szőnyeg 170 × 120", fa: "گبه ۱۷۰ × ۱۲۰" } },
      { id: "h-sumak", sku: "AZ-KIL-0003", cat: "kilims", price: 520, cost: 290, owner: "consign", name: { en: "Soumak kilim 150 × 100", hu: "Szumak kilim 150 × 100", fa: "گلیم سوماک ۱۵۰ × ۱۰۰" } }
    ];
    const pms = ["card", "card", "cash", "card", "revolut", "wise", "cash"], sales = [], orders = [];
    let s = 5001, o = 990;
    for (let d = 34; d >= 1; d--) {
      const n = rnd() < .25 ? 0 : 1 + Math.floor(rnd() * 2.2);
      for (let k = 0; k < n; k++) {
        const items = [];
        const m = 1 + Math.floor(rnd() * 2);
        for (let j = 0; j < m; j++) {
          const p = pool[Math.floor(rnd() * pool.length)];
          if (!items.some(i => i.id === p.id)) items.push({ id: p.id, sku: p.sku, cat: p.cat, owner: p.owner, name: p.name, price: p.price, cost: p.cost, qty: 1 + (rnd() < .2 ? 1 : 0) });
        }
        if (rnd() < .12) { const g = gone[Math.floor(rnd() * gone.length)]; items.push(Object.assign({ qty: 1 }, g)); }
        const sub = items.reduce((a, i) => a + i.price * i.qty, 0);
        const c = rnd() < .55 ? custs[Math.floor(rnd() * custs.length)] : null;
        const disc = c && rnd() < .3 ? Math.round(sub * .05) : 0;
        const t = now - d * day + Math.floor((10 + rnd() * 8) * 36e5) - (now % day);
        if (rnd() < .3) {
          const ship = 39;
          orders.push({ no: "AZ-" + (o++), date: t, chan: "online", lang: "en", cust: { name: c ? c.name : "Online guest", email: c ? c.email : "guest@example.com", phone: c ? c.phone : "", addr: "", city: c && c.id === "c3" ? "Wien" : "Budapest", zip: "", country: c && c.id === "c3" ? "Austria" : "Hungary", note: "" }, items: items.map(i => ({ id: i.id, name: i.name, price: i.price, qty: i.qty, cost: i.cost, cat: i.cat, owner: i.owner })), zone: "eu", sub, disc: 0, ship, total: sub + ship, pm: "card", status: "done", pts: true });
        } else {
          sales.push({ no: "S-" + (s++), date: t, chan: "pos", staff: rnd() < .5 ? "Ali" : "Sara", loc: rnd() < .8 ? "showroom" : "exhibition", items, sub, disc, pts: 0, gift: 0, total: sub - disc, pm: pms[Math.floor(rnd() * pms.length)], cust: c ? c.id : null, earned: c ? Math.floor((sub - disc) * PT_EARN) : 0 });
        }
      }
    }
    orders.unshift({ no: "AZ-" + (o++), date: now - 3 * 36e5, chan: "online", lang: "hu", cust: { name: "Katalin Szabó", email: "katalin.szabo@example.com", phone: "+36 30 987 6543", addr: "Andrássy út 12", city: "Budapest", zip: "1061", country: "Magyarország", note: "Kérem, délután szállítsák." }, items: [{ id: "termeh", name: SEED[3].name, price: 230, qty: 1, cost: 120, cat: "textiles", owner: "own" }], zone: "hu", sub: 230, disc: 0, ship: 15, total: 245, pm: "bank", status: "awaiting" });
    const codes = [
      { code: "WELCOME10", type: "pct", val: 10, until: now + 60 * day, uses: 3, max: null, cust: null, active: true },
      { code: "ANNA25", type: "eur", val: 25, until: now + 30 * day, uses: 0, max: 1, cust: "c1", active: true },
      { code: "NOWRUZ15", type: "pct", val: 15, until: now - 5 * day, uses: 11, max: null, cust: null, active: true }
    ];
    const gifts = [{ code: "GC-7F3K-2Q9M", init: 100, bal: 60, date: now - 50 * day, cust: "c5", to: "Corporate client" }];
    const ex = (dd, cat, amt, note) => ({ id: "e" + dd + cat, date: now - dd * day, cat, amt, note });
    const expenses = [ex(28, "rent", 1200, "Showroom, Orczy út"), ex(20, "event", 450, "Exhibition stand and lighting"), ex(14, "shipping", 180, "Packing material"), ex(9, "marketing", 150, "Meta ads"), ex(3, "other", 60, "Cleaning")];
    return { custs, sales, orders, codes, gifts, expenses, s, o };
  }
  function fresh() {
    const now = Date.now(), H = history(now);
    return {
      v: 2, lang: "en", posLang: "en", products: JSON.parse(JSON.stringify(SEED)), cart: [], orders: H.orders, seq: H.o, zone: "hu", draft: {}, code: "",
      pos: { sales: H.sales, saleSeq: H.s, holds: [], holdSeq: 301, customers: H.custs, codes: H.codes, gifts: H.gifts, expenses: H.expenses, seen: H.orders.filter(o => o.status === "done").map(o => o.no), loc: "showroom", supplier: "Partner workshop (consignment)" }
    };
  }
  function load() {
    let S = null;
    try { S = JSON.parse(localStorage.getItem(KEY)); } catch (e) { }
    if (!S || !Array.isArray(S.products) || !S.pos) { S = fresh(); save(S); }
    S.draft = S.draft || {}; S.zone = S.zone || "hu";
    return S;
  }
  function save(S) { try { localStorage.setItem(KEY, JSON.stringify(S)); return true; } catch (e) { return false; } }
  function reset() { const S = fresh(); save(S); return S; }
  /* discount codes are shared: a code made in the POS works in the online shop */
  function codeCheck(S, raw, sub, custId) {
    const code = String(raw || "").trim().toUpperCase(); if (!code) return { ok: false, err: "empty" };
    const c = S.pos.codes.find(x => x.code === code);
    if (!c || !c.active) return { ok: false, err: "invalid" };
    if (c.until && Date.now() > c.until) return { ok: false, err: "expired" };
    if (c.max && c.uses >= c.max) return { ok: false, err: "used" };
    if (c.cust && custId !== undefined && custId !== c.cust) return { ok: false, err: "other" };
    const amount = Math.min(sub, c.type === "pct" ? Math.round(sub * c.val / 100) : c.val);
    return { ok: true, code, amount, c };
  }
  const fee = (z, sub) => { const Z = ZONES.find(x => x.id === z) || ZONES[1]; return Z.free && sub >= Z.free ? 0 : Z.fee; };
  return { KEY, RATE, PT_EARN, PT_VAL, IMG, ZONES, LOCS, LIB, SEED, fresh, load, save, reset, codeCheck, fee };
})();

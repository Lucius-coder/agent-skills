
function findComp(name) {
  for (var i = 1; i <= app.project.numItems; i++) {
    var it = app.project.item(i);
    if (it && it.typeName === "Composition" && it.name === name) return it;
  }
  return null;
}
var main = findComp("scene-010-011");
if (!main) { writeLn("ERR no main comp"); } else {
  var FPS = 24;
  function T(f) { return (f - 1) / FPS; }
  // PS_UI soft focus (blur) inside the app mock
  
  var __c = findComp("APP_SCREEN");
  if (__c) { var __l = __c.layer("PS_UI"); if (__l) { var __fx = __l.property("ADBE Effect Parade");
    var __e = __fx.addProperty("ec.blur.gaussian"); __e.property(1).setValue(9.0); } }

  // APP screen: opacity fade (to 4.65% ghost) + slow zoom tail
  var appL = main.layer("APP_SCREEN");
  if (appL) {
    var trg = appL.property("ADBE Transform Group");
    var op = trg.property("ADBE Opacity");
    var AO = {"1": 0.953, "2": 0.905, "3": 0.855, "4": 0.776, "5": 0.736, "6": 0.664, "7": 0.577, "8": 0.482, "9": 0.349, "10": 0.0465};
    for (var k in AO) { op.setValueAtTime(T(parseInt(k)), AO[k] * 100); }
    var sc = trg.property("ADBE Scale");
    var AS = {"1": 100.016, "2": 100.04400000000001, "3": 100.072, "4": 100.10000000000001, "5": 100.128, "6": 100.156, "7": 100.18400000000001, "8": 100.212, "9": 100.24000000000001, "10": 100.268};
    for (var k2 in AS) { sc.setValueAtTime(T(parseInt(k2)), [AS[k2], AS[k2], 100]); }
  } else { writeLn("ERR missing APP_SCREEN"); }
  // diagram overlay fade in
  var DIAG = ["PILL_1", "PILL_2", "PILL_3", "PILL_4", "PILL_5", "PILL_6", "PILL_7", "LBL_1", "LBL_2", "LBL_3", "LBL_4", "LBL_5A", "LBL_5B", "LBL_6", "LBL_7A", "LBL_7B", "CONN_1", "CONN_2", "CONN_3", "CONN_4", "CONN_5", "CHROME_BULLET", "CHROME_TL", "CHROME_BL", "CHROME_BR"];
  var DO = {"1": 0.31, "2": 0.51, "3": 0.57, "4": 0.82, "5": 0.86, "6": 0.89, "7": 0.94, "8": 0.97, "9": 1.0, "10": 1.0};
  for (var d = 0; d < DIAG.length; d++) {
    var l = main.layer(DIAG[d]);
    if (!l) { writeLn("ERR missing " + DIAG[d]); continue; }
    var o = l.property("ADBE Transform Group").property("ADBE Opacity");
    for (var k3 in DO) { o.setValueAtTime(T(parseInt(k3)), DO[k3] * 100); }
  }
  writeLn("OK scene-010-011 animation (" + DIAG.length + " diagram layers)");
}

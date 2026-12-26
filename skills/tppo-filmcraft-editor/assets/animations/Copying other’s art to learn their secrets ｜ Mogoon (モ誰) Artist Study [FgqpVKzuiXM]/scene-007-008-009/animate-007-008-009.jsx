
function findComp(name) {
  for (var i = 1; i <= app.project.numItems; i++) {
    var it = app.project.item(i);
    if (it && it.typeName === "Composition" && it.name === name) return it;
  }
  return null;
}
var main = findComp("scene-007-008-009");
if (!main) { writeLn("ERR no main comp"); } else {
  var FPS = 24;
  function T(f) { return (f - 1) / FPS; }
  var CARDS = [["A", 1, 11, [3.25, 1.4, 0.0]], ["B", 11, 21, [2.75, 1.0, 0.0]], ["C", 21, 31, [3.25, 1.4, 0.0]], ["D", 31, 41, [2.75, 1.2, 0.0]], ["E", 41, 87, [2.75, 1.2, 0.0]]];   // [name, inF, outF, [s0,s1,s2]]
  for (var c = 0; c < CARDS.length; c++) {
    var cd = CARDS[c];
    var l = main.layer("CARD_" + cd[0]);
    if (!l) { writeLn("ERR missing CARD_" + cd[0]); continue; }
    l.inPoint = T(cd[1]);
    l.outPoint = T(cd[2]);
    var fx = l.property("ADBE Effect Parade");
    var blur = fx.addProperty("ec.blur.gaussian");
    if (!blur) { writeLn("ERR no gaussian on " + cd[0]); continue; }
    var bp = blur.property(1);
    for (var k = 0; k < 3; k++) {
      // local 0-based frame k -> comp time T(cd[1] + k); 24 fps
      bp.setValueAtTime((cd[1] - 1 + k) / FPS, cd[3][k]);
    }
    // hold the sharp value to the end of the layer
    bp.setValueAtTime((cd[2] - 1) / FPS, 0.0);
  }
  // Card E slow linear Ken-Burns zoom-in (captions are separate layers, not zoomed)
  var e = main.layer("CARD_E");
  if (e) {
    var tr = e.property("ADBE Transform Group");
    var anc = tr.property("ADBE Anchor Point");
    var pos = tr.property("ADBE Position");
    anc.setValue([960.0, 1255.5]);
    pos.setValue([960.0, 1255.5]);
    var sc = tr.property("ADBE Scale");
    var S0 = 1 + 0.000402 * (0 - 3.0);
    var S45 = 1 + 0.000402 * (45 - 3.0);
    var S46 = 1 + 0.000402 * (46 - 3.0);
    sc.setValueAtTime((41 - 1) / FPS, [S0 * 100, S0 * 100, 100]);
    sc.setValueAtTime((86 - 1) / FPS, [S45 * 100, S45 * 100, 100]);
    sc.setValueAtTime((87 - 1) / FPS, [S46 * 100, S46 * 100, 100]);
  } else { writeLn("ERR missing E"); }
  // subtitles: hard-cut visibility only
  var SUBS = [["SUB_1", 38, 73], ["SUB_2", 73, 87]];   // [name, inF, outF]
  for (var s = 0; s < SUBS.length; s++) {
    var sl = main.layer(SUBS[s][0]);
    if (!sl) { writeLn("ERR missing " + SUBS[s][0]); continue; }
    sl.inPoint = T(SUBS[s][1]);
    sl.outPoint = T(SUBS[s][2]);
  }
  writeLn("OK scene-007-008-009 animation");
}

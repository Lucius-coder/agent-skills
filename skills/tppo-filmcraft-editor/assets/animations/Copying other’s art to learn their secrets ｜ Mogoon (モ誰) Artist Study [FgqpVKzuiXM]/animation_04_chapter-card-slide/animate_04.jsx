var comp = app.project.activeItem || app.project.item(1);
comp.duration = 2.0;
comp.frameRate = 24;
var panel = comp.layer("CARD_PANEL");
if (panel) {
  var p = panel.property("Position");
  var pv = p.valueAtTime(0, false);
  p.setValueAtTime(0, [pv[0] + 1920, pv[1]]);
  p.setValueAtTime(10/24, pv);
  p.setValueAtTime(38/24, pv);
  p.setValueAtTime(48/24, [pv[0] - 1920, pv[1]]);
}
var items = ["CHAPTER_NUM", "CHAPTER_TITLE"];
for (var i = 0; i < items.length; i++) {
  var l = comp.layer(items[i]);
  if (!l) continue;
  var lp = l.property("Position");
  var lpv = lp.valueAtTime(0, false);
  lp.setValueAtTime(2/24, [lpv[0] + 1200, lpv[1]]);
  lp.setValueAtTime(12/24, lpv);
  lp.setValueAtTime(36/24, lpv);
  lp.setValueAtTime(46/24, [lpv[0] - 1200, lpv[1]]);
}
writeLn("OK animation_04");

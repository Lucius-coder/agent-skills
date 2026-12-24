var comp = app.project.activeItem || app.project.item(1);
comp.duration = 3.0;
comp.frameRate = 24;
var head = ["KICKER_PILL", "KICKER_TEXT", "HEADING"];
for (var h = 0; h < head.length; h++) {
  var hl = comp.layer(head[h]);
  if (!hl) continue;
  hl.property("Opacity").setValueAtTime(0, 0);
  hl.property("Opacity").setValueAtTime(6/24, 100);
}
for (var i = 1; i <= 4; i++) {
  var l = comp.layer("ITEM_" + i);
  if (!l) continue;
  var t0 = 6/24 + (i - 1) * (8/24);
  var p = l.property("Position"); var pv = p.valueAtTime(0, false);
  p.setValueAtTime(t0, [pv[0] - 80, pv[1]]);
  p.setValueAtTime(t0 + 8/24, pv);
  var o = l.property("Opacity");
  o.setValueAtTime(t0, 0);
  o.setValueAtTime(t0 + 4/24, 100);
}
writeLn("OK animation_09");

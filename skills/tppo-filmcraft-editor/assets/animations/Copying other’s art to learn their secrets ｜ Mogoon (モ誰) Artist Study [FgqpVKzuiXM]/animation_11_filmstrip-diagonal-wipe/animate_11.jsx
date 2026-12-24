var comp = app.project.activeItem || app.project.item(1);
comp.duration = 2.5;
comp.frameRate = 24;
for (var i = 1; i <= 9; i++) {
  var l = comp.layer("PLACEHOLDER_0" + i);
  if (!l) continue;
  var t0 = (i - 1) * (2/24);
  var p = l.property("Position"); var pv = p.valueAtTime(0, false);
  p.setValueAtTime(t0, [pv[0] - 240, pv[1] + 240]);
  p.setValueAtTime(t0 + 10/24, pv);
  var o = l.property("Opacity");
  o.setValueAtTime(t0, 0);
  o.setValueAtTime(t0 + 4/24, 100);
}
writeLn("OK animation_11");

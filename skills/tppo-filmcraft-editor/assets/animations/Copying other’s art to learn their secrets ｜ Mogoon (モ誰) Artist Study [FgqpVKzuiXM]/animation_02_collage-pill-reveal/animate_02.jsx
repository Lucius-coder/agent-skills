var comp = app.project.activeItem || app.project.item(1);
comp.duration = 3.0;
comp.frameRate = 24;
for (var i = 1; i <= 8; i++) {
  var nm = "PLACEHOLDER_0" + i;
  var l = comp.layer(nm);
  if (!l) continue;
  var t0 = (i - 1) * (2/24);
  var t1 = t0 + (10/24);
  var p = l.property("Position");
  var pv = p.valueAtTime(0, false);
  var dy = (i <= 4) ? -80 : 80;
  p.setValueAtTime(t0, [pv[0], pv[1] + dy]);
  p.setValueAtTime(t1, pv);
  var op = l.property("Opacity");
  op.setValueAtTime(t0, 0);
  op.setValueAtTime(t0 + (5/24), 100);
}
var pillNames = ["PILL_BG", "PILL_TEXT"];
for (var j = 0; j < pillNames.length; j++) {
  var pl = comp.layer(pillNames[j]);
  if (!pl) continue;
  var ps = pl.property("Scale");
  var sv = ps.valueAtTime(0, false);
  ps.setValueAtTime(14/24, [0, 0]);
  ps.setValueAtTime(22/24, [sv[0]*1.06, sv[1]*1.06]);
  ps.setValueAtTime(26/24, sv);
}
writeLn("OK animation_02");

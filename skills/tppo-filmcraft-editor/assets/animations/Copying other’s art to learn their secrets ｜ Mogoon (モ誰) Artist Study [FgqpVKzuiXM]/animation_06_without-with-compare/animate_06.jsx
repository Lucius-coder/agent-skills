var comp = app.project.activeItem || app.project.item(1);
comp.duration = 2.8;
comp.frameRate = 24;
var lefts = ["PLACEHOLDER_01", "LABEL_LEFT"];
var rights = ["PLACEHOLDER_02", "LABEL_RIGHT"];
for (var i = 0; i < lefts.length; i++) {
  var l = comp.layer(lefts[i]);
  if (!l) continue;
  var p = l.property("Position");
  var pv = p.valueAtTime(0, false);
  p.setValueAtTime(0, [pv[0] - 260, pv[1]]);
  p.setValueAtTime(12/24, pv);
  l.property("Opacity").setValueAtTime(0, 0);
  l.property("Opacity").setValueAtTime(6/24, 100);
}
for (var j = 0; j < rights.length; j++) {
  var r = comp.layer(rights[j]);
  if (!r) continue;
  var rp = r.property("Position");
  var rpv = rp.valueAtTime(0, false);
  rp.setValueAtTime(6/24, [rpv[0] + 260, rpv[1]]);
  rp.setValueAtTime(18/24, rpv);
  r.property("Opacity").setValueAtTime(6/24, 0);
  r.property("Opacity").setValueAtTime(12/24, 100);
}
writeLn("OK animation_06");
